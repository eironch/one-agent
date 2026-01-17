const fs = require('fs');
const path = require('path');

const EXCLUDES = [
  'node_modules',
  '.git',
  '.agent/memory',
  '.agent/logic', // Exclude self if desired
  'dist',
  'build',
  '.vsix'
];

function generateTree(dir, prefix = '') {
  const files = fs.readdirSync(dir);
  let tree = '';

  const filteredFiles = files.filter(file => {
    const fullPath = path.join(dir, file);
    const relPath = path.relative(process.cwd(), fullPath).replace(/\\/g, '/');
    return !EXCLUDES.some(exclude => relPath === exclude || relPath.startsWith(exclude + '/'));
  });

  filteredFiles.forEach((file, index) => {
    const isLast = index === filteredFiles.length - 1;
    const fullPath = path.join(dir, file);
    const stats = fs.statSync(fullPath);
    const isDirectory = stats.isDirectory();

    tree += `${prefix}${isLast ? '└── ' : '├── '}${file}${isDirectory ? '/' : ''}\n`;

    if (isDirectory) {
      tree += generateTree(fullPath, `${prefix}${isLast ? '    ' : '│   '}`);
    }
  });

  return tree;
}

const treeOutput = `/\n${generateTree(process.cwd())}`;
console.log(treeOutput);

// Target: All tree outputs MUST be written to .context/hierarchy.md per gemini.md rules.
const targetDir = path.join(process.cwd(), '.context');
const targetFile = path.join(targetDir, 'hierarchy.md');

if (!fs.existsSync(targetDir)) {
  fs.mkdirSync(targetDir, { recursive: true });
}

fs.writeFileSync(targetFile, `# Project Hierarchy\n\nLast Updated: ${new Date().toISOString()}\n\n\`\`\`\n${treeOutput}\`\`\``);
console.log(`\n✅ Project tree written to ${targetFile}`);
