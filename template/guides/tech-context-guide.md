# Tech Context Guide

The Tech Context documents the architecture, dependencies, and environment standards of the codebase.

## File Location
`.context/tech_context.md`

## Key Sections

### 1. Technology Stack
- **Frontend**: Frameworks (React, Next.js), Styling (Tailwind, CSS-in-JS), State Management.
- **Backend**: Frameworks (Express, Fastify), Language (Node.js, Python).
- **Database**: Type (Relational, NoSQL), ORM/ODM used.

### 2. Architecture Patterns
- **Patterns**: (e.g., MVC, Micro-frontends, Monorepo).
- **Directory Structure**: Define where key logic resides.

### 3. Development Workflow
- **Prerequisites**: Node version, Global installs.
- **Scripts**: Key `npm`/`pnpm` scripts (start, build, test).
- **Environment**: Required `.env` variables and their purpose.

### 4. Code Standards
- **Linting**: Rules and specialized configurations.
- **Patterns**: API communication standards, error handling, etc.

## Maintenance Protocol
- Run `context-refresh` whenever dependencies change.
- Update this file manually when adding new architectural layers or switching libraries.
