---
name: design-system
description: Keep a mobile app to its own design system - DESIGN.md, tokens and shared components. Use before writing any colour, font, size, space, corner, shadow or animation, when the design check fails, when a token or component is missing or conflicts, or when the look drifts between screens.
---

# Keep to the design system

**Order of authority:** decisions the project's people made, then DESIGN.md and its tokens, then the platform's conventions, then other apps, then this plugin.

- Look for an existing component before drawing one, and for a token before writing a number.
- Nothing fits? Add a **named** token with one line on where it is used. Two rules disagree? Show both, recommend one, ask.
- Fix the shared component, not each screen.
- A light and a dark value for every colour. A colour that works on one ground can look like another colour on the next: judge it in a screenshot.
- Watch what lies on top of a brand colour. A see-through black dulls it, and the system adds one behind sheets.

`python3 ${CLAUDE_PLUGIN_ROOT}/scripts/check_design.py` fails on new raw values. It also runs after each edit and before you finish. When it fails: use a token, or add one. `--accept` is for a value that honestly belongs to one drawing, and a person sees that line in review. Never use it to get past the check.

After a decision, write it in DESIGN.md with who and when, in the same change.
