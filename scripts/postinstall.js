#!/usr/bin/env node

const fs = require("fs-extra");
const path = require("path");

// When installed as a dependency, the root of the project is usually 2 levels up from node_modules/one-agent/package/
// However, pnpm and different setups vary. We'll look for the first directory containing package.json above node_modules.
function findProjectRoot(currentDir) {
  const parent = path.dirname(currentDir);
  if (currentDir === parent) return null; // Reached system root
  
  if (fs.existsSync(path.join(currentDir, "package.json")) && !currentDir.includes("node_modules")) {
    return currentDir;
  }
  return findProjectRoot(parent);
}

async function init() {
  try {
    const pkgDir = path.join(__dirname, "..");
    const templateDir = path.join(pkgDir, "template");
    
    // Attempt to find the user's project root
    const projectRoot = findProjectRoot(process.cwd());
    
    if (!projectRoot) {
      console.log("[one-agent] Could not determine project root. Skipping auto-initialization.");
      return;
    }

    const targetDir = path.join(projectRoot, ".agent");

    if (await fs.pathExists(targetDir)) {
      console.log("[one-agent] .agent directory already exists. Skipping.");
    } else {
      console.log(`[one-agent] Initializing .agent core in ${projectRoot}...`);
      await fs.copy(templateDir, targetDir);
      console.log("[one-agent] ✔ .agent core initialized.");
    }
  } catch (err) {
    console.error("[one-agent] Initialization failed:", err.message);
  }
}

init();
