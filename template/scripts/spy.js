const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');

const name = process.argv[2];
const command = process.argv[3];
const args = process.argv.slice(4);

if (!name || !command) {
  console.error('Usage: node spy.js <log-name> <command> [args...]');
  process.exit(1);
}

const logDir = path.join(__dirname, '..', 'logs');
if (!fs.existsSync(logDir)) {
  fs.mkdirSync(logDir, { recursive: true });
}

const logFile = path.join(logDir, `${name}.log`);
const logStream = fs.createWriteStream(logFile, { flags: 'a' });

// Log start marker
logStream.write(`\n--- SPY SESSION START: ${new Date().toISOString()} ---\n`);
logStream.write(`Command: ${command} ${args.join(' ')}\n\n`);

const child = spawn(command, args, {
  shell: true,
  stdio: ['inherit', 'pipe', 'pipe']
});

child.stdout.on('data', (data) => {
  process.stdout.write(data);
  logStream.write(data);
});

child.stderr.on('data', (data) => {
  process.stderr.write(data);
  logStream.write(data);
});

child.on('close', (code) => {
  logStream.write(`\n--- SPY SESSION END: ${new Date().toISOString()} (Exit Code: ${code}) ---\n`);
  logStream.end();
  process.exit(code);
});

process.on('SIGINT', () => {
  child.kill('SIGINT');
});

process.on('SIGTERM', () => {
  child.kill('SIGTERM');
});
