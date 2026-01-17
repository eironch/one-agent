#!/usr/bin/env node

const fs = require("fs-extra");
const path = require("path");
const { program } = require("commander"); // Assuming commander for better CLI UX, or just simple process.argv
const execa = require("execa");
const chalk = require("chalk");

const args = process.argv.slice(2);
const command = args[0];

const PKG_ROOT = path.join(__dirname, "..");
const AGENT_TEMPLATE = path.join(PKG_ROOT, "template");

async function init() {
  const targetDir = path.join(process.cwd(), ".agent");
  const targetContext = path.join(process.cwd(), ".context");

  console.log(chalk.blue("Initializing One-Agent..."));

  if (await fs.pathExists(targetDir)) {
    console.log(chalk.yellow(".agent directory already exists. Skipping core initialization."));
  } else {
    await fs.copy(AGENT_TEMPLATE, targetDir);
    console.log(chalk.green("✔ .agent core initialized."));
  }

  if (!(await fs.pathExists(targetContext))) {
    await fs.ensureDir(targetContext);
    await fs.writeFile(path.join(targetContext, "README.md"), "# Project Context\n\nInitialize your mission and tech stack here.");
    console.log(chalk.green("✔ .context skeleton created."));
  }

  console.log(chalk.bold.green("\nOne-Agent is ready! Run 'one-agent dev' to start the build-fix loop."));
}

async function runDev() {
  const controllerPath = path.join(process.cwd(), ".agent", "scripts", "live-debug-controller.js");
  if (!(await fs.pathExists(controllerPath))) {
    console.error(chalk.red("Error: .agent/scripts/live-debug-controller.js not found. Run 'one-agent init' first."));
    process.exit(1);
  }

  console.log(chalk.cyan("Starting One-Agent Build-Fix Loop..."));
  const proc = execa("node", [controllerPath], { stdio: "inherit" });
  await proc;
}

async function main() {
  switch (command) {
    case "init":
      await init();
      break;
    case "dev":
      await runDev();
      break;
    default:
      console.log(`
Usage: one-agent [command]

Commands:
  init    Initialize .agent and .context folders in the current project
  dev     Start the automated build-fix loop
      `);
      break;
  }
}

main().catch((err) => {
  console.error(chalk.red("Fatal error:"), err);
  process.exit(1);
});
