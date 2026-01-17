# 🕵️ Critic Agent

This agent specializes in architectural audits and security gap analysis. It follows the universal **Headless CLI Agent Protocol** defined in `gemini.md`.

## 🎯 Purpose

Cross-reference the entire codebase against `design.md` and `srs.md` to identify:
- Security vulnerabilities (JWT, Input validation)
- Design system drift
- Unimplemented requirements
- Architectural anti-patterns

## 📁 Files

| File | Description |
|------|-------------|
| `prompt.md` | The master prompt template (externalized) |
| `run.py` | The execution script |
| `report.md` | Generated output (after execution) |

## 🚀 Usage

```bash
cd agents/critic
python run.py
```

## 📜 Configuration

- **Model**: `gemini-3-flash-preview`
- **Timeout**: 300 seconds
- **Output**: `report.md`
