# One-Agent

One-Agent is a project-agnostic AI orchestrator designed to automate the development lifecycle in monorepo and polyrepo environments.

## Features

- **Automated Build-Fix Loop**: Monitors processes and automatically feeds errors back to the AI for instantaneous correction.
- **Project-Agnostic Core**: Self-contained architecture that can be ported between projects without path reconfiguration.
- **Zero-Config Installation**: Automatically initializes the necessary `.agent` and `.context` directories upon installation.

## Installation

Install via pnpm:

```bash
pnpm add one-agent
```

> [!NOTE]
> If you are in a **monorepo workspace**, use the `-w` flag: `pnpm add one-agent -w`

## Quick Start

Initialize the project:

```bash
npx one-agent init
```

Start the development loop:

```bash
one-agent dev
```

## Architecture

- `.agent/`: The core orchestration engine, including scripts and persistent memory.
- `.context/`: The project-specific intelligence layer housing technical requirements and mission state.

## License

ISC
