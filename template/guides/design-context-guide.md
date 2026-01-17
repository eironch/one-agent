# Design Context Guide

The Design Context defines the visual identity, UI/UX standards, and component philosophy of the project. This ensures consistency across all frontend interfaces.

## File Location
`.context/design_context.md`

## Key Sections

### 1. Visual Philosophy
- **Aesthetic**: Describe the overall vibe (e.g., Neobrutalism, Premium Minimalist, Glassmorphism).
- **Core Rules**: High-level visual constraints (e.g., "Always use 2px borders", "No gradients").

### 2. Color Palette
- **Primary**: Brand colors.
- **Secondary/Neutral**: Backgrounds, borders, text colors.
- **Accents**: Reserved for feedback (Success, Warning, Error).
- **Implementation**: List CSS variables or Tailwind configuration.

### 3. Typography
- **Primary Font**: Font family and weights.
- **Hierarchy**: H1, H2, Body, Caption sizes and weights.

### 4. Components & Layout
- **Containers**: Max widths, padding, gaps.
- **Elevation**: Shadow standards (`shadow-neo`, `shadow-sm`, etc.).
- **Interactions**: Hover effects, transitions, and animations.

## Maintenance Protocol
- Update this file whenever a new shared component is designed or the color palette evolves.
- Use screenshots/mockups (embedded as relative paths) for visual reference.
