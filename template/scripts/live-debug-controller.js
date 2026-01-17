const fs = require("fs-extra");
const path = require("path");
const chokidar = require("chokidar");
const execa = require("execa");
const chalk = require("chalk");
const logSymbols = require("log-symbols");

const AGENT_ROOT = path.join(__dirname, "..");
const PROJECT_ROOT = path.join(AGENT_ROOT, "..");
const STATUS_FILE = path.join(AGENT_ROOT, "status.md");
const LOG_DIR = path.join(AGENT_ROOT, "logs");
const ERROR_LOG = path.join(LOG_DIR, "live_debug_error.log");
const AUDIT_REPORT = path.join(AGENT_ROOT, "audit_report.md");
const EXAMPLE_PROJECT = path.join(PROJECT_ROOT, "example_project");

fs.ensureDirSync(LOG_DIR);

let children = [];
let errorCaptured = false;

function log(msg, type = "info") {
  const timestamp = new Date().toISOString();
  let prefix = chalk.blue(`[${timestamp}]`);
  if (type === "success") prefix = chalk.green(logSymbols.success);
  if (type === "error") prefix = chalk.red(logSymbols.error);
  if (type === "warning") prefix = chalk.yellow(logSymbols.warning);
  console.log(`${prefix} ${msg}`);
}

async function writeStatus(status, message = "") {
  const content = `---
status: ${status}
timestamp: ${new Date().toISOString()}
---
${message}`;
  try {
    await fs.writeFile(STATUS_FILE, content);
    log(`Status: ${chalk.bold(status)}`, "info");
  } catch (err) {
    log(`Status Write Error: ${err.message}`, "error");
  }
}

function stopAll() {
  if (children.length > 0) {
    log("Stopping all processes...");
    children.forEach((child) => child.kill("SIGTERM", { forceKillAfterTimeout: 2000 }));
    children = [];
  }
}

function parseErrors(data, source) {
  const msg = data.toString();
  // Regex for common JS/Node error patterns
  const patterns = [
    /(?:Error|Exception|Fail):?\s+(.*)/i,
    /([a-zA-Z]:\\[^:\s]+\.js):(\d+)(?::(\d+))?/, // Windows paths
    /(\/[^:\s]+\.js):(\d+)(?::(\d+))?/, // Unix paths
  ];

  let hasError = false;
  patterns.forEach((regex) => {
    if (regex.test(msg)) {
      hasError = true;
    }
  });

  // Heuristic for general failure
  if (msg.toLowerCase().includes("error") || msg.toLowerCase().includes("fail")) {
      hasError = true;
  }

  if (hasError) {
    fs.appendFileSync(ERROR_LOG, `[${source}] ${msg}\n`);
    if (!errorCaptured) {
      errorCaptured = true;
      log(`Issue detected in ${source}!`, "error");
      writeStatus(
        "FIXING",
        `Critical issue in ${source}. Check .agent/logs/live_debug_error.log`
      );
    }
  }
}

async function startProcesses() {
  stopAll();
  errorCaptured = false;
  log("Launching monorepo processes...", "info");

  if (await fs.pathExists(ERROR_LOG)) {
    await fs.unlink(ERROR_LOG);
  }

  try {
    const server = execa("pnpm", ["dev:server"], { 
      cwd: EXAMPLE_PROJECT, 
      all: true,
      env: { ...process.env, FORCE_COLOR: "true" }
    });
    
    const client = execa("pnpm", ["dev:client"], { 
       cwd: EXAMPLE_PROJECT, 
       all: true,
       env: { ...process.env, FORCE_COLOR: "true" }
    });

    children.push(server, client);

    server.all.on("data", (d) => parseErrors(d, "SERVER"));
    client.all.on("data", (d) => parseErrors(d, "CLIENT"));

    // Handle unexpected exits
    [server, client].forEach((proc, idx) => {
      const name = idx === 0 ? "SERVER" : "CLIENT";
      proc.on("exit", (code) => {
        if (code !== 0 && code !== null && !errorCaptured) {
          log(`${name} exited unexpectedly (code ${code})`, "error");
          writeStatus("FIXING", `${name} crashed with code ${code}`);
        }
      });
    });

    // Stability timer
    setTimeout(async () => {
      if (!errorCaptured) {
        log("Initial stability reached. Running UI verification...", "info");
        try {
          await execa("node", ["scripts/verify-ui.js"], { cwd: PROJECT_ROOT });
          log("System stable and UI verified.", "success");
          writeStatus("STABLE", "Processes running and UI verified. Send GO_AUDIT when ready.");
        } catch (vErr) {
          log(`UI Verification failed: ${vErr.message}`, "warning");
          writeStatus("STABLE", "Processes running but UI verification failed. Check if port is correct.");
        }
      }
    }, 8000); 

  } catch (err) {
    log(`Launch Failure: ${err.message}`, "error");
    writeStatus("FIXING", `Failed to start: ${err.message}`);
  }
}

async function runAudit() {
  log("Starting Gemini CLI Audit...", "info");
  try {
    const { all } = await execa("gemini", [
      "-p",
      "Analyze the entire codebase for logic flaws, security vulnerabilities, or performance bottlenecks.",
    ], { all: true });

    await fs.writeFile(AUDIT_REPORT, all);
    log("Audit completed.", "success");
    writeStatus("AUDITED", "Review .agent/audit_report.md. Send GO_COMPLETE if clean.");
  } catch (err) {
    log(`Audit Failed: ${err.message}`, "error");
    await fs.writeFile(AUDIT_REPORT, err.all || err.message);
    writeStatus("FIXING", "Audit process failed or found critical flaws.");
  }
}

// Watcher setup
const watcher = chokidar.watch(STATUS_FILE, {
  persistent: true,
  ignoreInitial: false,
  usePolling: false, // native events are faster
});

log("Phase 2 Controller Active. Watching status.md...", "success");

watcher.on("change", async (path) => {
  try {
    const content = await fs.readFile(STATUS_FILE, "utf8");
    if (content.includes("GO_RUN")) {
      await startProcesses();
    } else if (content.includes("GO_AUDIT")) {
      await runAudit();
    } else if (content.includes("GO_COMPLETE")) {
      log("Finalized. Cleaning up...", "success");
      stopAll();
      process.exit(0);
    }
  } catch (err) {
    log(`Watcher Error: ${err.message}`, "error");
  }
});

// Initial state
if (!fs.existsSync(STATUS_FILE)) {
  writeStatus("IDLE", "Standing by. Send GO_RUN to begin.");
}
