const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

const rootDir = process.cwd();
const contextDir = path.join(rootDir, '.context');

// Ensure .context exists
if (!fs.existsSync(contextDir)) {
  fs.mkdirSync(contextDir, { recursive: true });
}

async function refresh() {
  console.log('🔄 Refreshing Project Context intelligence layer...');

  const data = {
    name: path.basename(rootDir),
    subprojects: [],
    techStack: new Set(),
    mission: "Project mission not detected.",
    version: "1.0.0"
  };

  // 1. Detect Subprojects & Tech Stack Changes
  const directories = fs.readdirSync(rootDir, { withFileTypes: true })
    .filter(dirent => dirent.isDirectory() && !dirent.name.startsWith('.'))
    .map(dirent => dirent.name);

  for (const dir of directories) {
    const pkgPath = path.join(rootDir, dir, 'package.json');
    if (fs.existsSync(pkgPath)) {
      try {
        const pkg = JSON.parse(fs.readFileSync(pkgPath, 'utf8'));
        data.subprojects.push({ name: dir, version: pkg.version || '0.0.0' });
        
        // Dynamic tech detection (expandable)
        const deps = { ...pkg.dependencies, ...pkg.devDependencies };
        if (deps.react) data.techStack.add('React');
        if (deps.express) data.techStack.add('Node/Express');
        if (deps.mongoose || deps.mongodb) data.techStack.add('MongoDB');
        if (deps.vite) data.techStack.add('Vite');
        if (deps.tailwindcss) data.techStack.add('Tailwind CSS');
        if (deps['socket.io'] || deps['socket.io-client']) data.techStack.add('Real-time (Socket.io)');
        if (deps.langchain) data.techStack.add('AI/LLM (LangChain)');
      } catch (e) {
        console.warn(`⚠️ Could not parse package.json in ${dir}`);
      }
    }
  }

  // 2. Extract Mission Updates from Core Documentation
  const docPaths = [
    path.join(rootDir, 'GEMINI.md'),
    path.join(rootDir, 'README.md')
  ];

  // Also check detected sub-projects for GEMINI.md
  for (const sub of data.subprojects) {
    docPaths.push(path.join(rootDir, sub.name, 'GEMINI.md'));
    docPaths.push(path.join(rootDir, sub.name, 'README.md'));
  }

  for (const docPath of docPaths) {
    if (fs.existsSync(docPath)) {
      const content = fs.readFileSync(docPath, 'utf8');
      const missionMatch = content.match(/# Project Overview\n\n([\s\S]*?)\n\n/) || 
                           content.match(/## Overview\n\n([\s\S]*?)\n\n/);
      if (missionMatch) {
        data.mission = missionMatch[1].trim();
        break;
      }
    }
  }

  // 3. Update .context/config.json
  const config = {
    projectName: data.name,
    version: data.version,
    subprojects: data.subprojects,
    techStack: Array.from(data.techStack),
    lastSync: new Date().toISOString()
  };
  fs.writeFileSync(path.join(contextDir, 'config.json'), JSON.stringify(config, null, 2));

  // 4. Update .context/README.md
  const readme = `# 🎯 Project Context: ${data.name}

## Mission
${data.mission}

## Tech Stack
${Array.from(data.techStack).sort().map(t => `- ${t}`).join('\n')}

---
*Auto-synced by Antigravity context-refresh*
`;
  fs.writeFileSync(path.join(contextDir, 'README.md'), readme);

  // 5. Update .context/context.md (Technical Blueprint)
  const context = `# 🧠 Technical Context

## Monorepo Architecture
${data.subprojects.map(s => `- **${s.name}** (v${s.version})`).join('\n')}

## Core Capabilities
- **Agnostic Logic**: Defined in \`.agent/\` (Portable)
- **Intelligence Layer**: Defined in \`.context/\` (Project-specific)

---
Last Verified: ${new Date().toLocaleString()}
`;
  fs.writeFileSync(path.join(contextDir, 'context.md'), context);

  // 6. Mandatory Hierarchy Sync
  console.log('🌲 Triggering hierarchy.md update...');
  try {
    execSync('node .agent/skills/tree-generator/scripts/generate-tree.js');
  } catch (e) {
    console.error('⚠️ Tree generator failed.');
  }

  console.log('✅ Context Intelligence Layer Refreshed!');
}

refresh().catch(console.error);
