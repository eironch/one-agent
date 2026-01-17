# 🎨 Design Agent

This agent specializes in visual audits, UI standards research, and design system alignment.

## 🎯 Purpose

Ensure the 'Animo Alert' interface reaches a "Premium/WOW" state by:
- Analyzing nested page hierarchies
- Recommending high-quality UI libraries
- Suggesting premium color palettes and typography
- Auditing accessibility compliance

## 📁 Files

| File | Description |
|------|-------------|
| `prompt.md` | The master prompt template (externalized) |
| `run.py` | The execution script |
| `report.md` | Generated output (after execution) |

## 🚀 Usage

```bash
cd agents/design
python run.py
```

## 📜 Configuration

- **Model**: `gemini-3-flash-preview`
- **Timeout**: 300 seconds
- **Output**: `report.md`
