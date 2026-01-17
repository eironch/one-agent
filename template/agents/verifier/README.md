# 🧪 Verifier Agent

This agent specializes in interactive functional testing, navigation audits, and visual debugging using the Browser Sub-Agent.

## 🎯 Purpose

Ensure 'Animo Alert' is production-ready by:
- Verifying all user flows (Auth -> Dashboard -> Pet Profile -> Vaccination)
- Debugging UI/UX glitches in real-time
- Leveraging developer shortcuts to accelerate verification cycles

## 📁 Files

| File | Description |
|------|-------------|
| `prompt.md` | The master prompt template (externalized) |
| `flows.md` | Test scenarios and user journeys |
| `report.md` | Generated output (after execution) |

## 🚀 Usage

This agent is typically invoked by Antigravity's browser sub-agent. It reads `flows.md` for test scenarios.

## 🔧 Dev Shortcuts

| Shortcut | Description |
|----------|-------------|
| Auto-Fill | Pre-fills login form with test credentials |
| Auto-Login | Bypasses login entirely for rapid testing |

## 📜 Test Credentials

```
Email: user@app.com
Password: user@app.com
```
