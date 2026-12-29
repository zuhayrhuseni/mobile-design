---
name: ui-audit
description: Audit a running mobile app for what is broken, off-brand or cheap-looking, and report findings by root cause for a person to mark. Use when asked to audit, review or check the design of an app, a flow or a set of screens, or why an app looks vibe-coded.
---

# Audit the running app

Work from screenshots of the running app, never from its code alone. Use `${CLAUDE_PLUGIN_ROOT}/references/audit-checklist.md`: three separate results (works, follows the rules, looks premium). Passing one says nothing about the next.

1. List the screens and the states of each: empty, loading, error, success, long names, offline.
2. Photograph them with `scripts/shots.py`: one small and one large phone, light and dark, normal and largest text, with the keyboard up where there is a field. **Open each image at full size.** Problems hide in contact sheets.
3. Tap through the main journeys with `scripts/flow.py`.
4. Before reporting, try to prove each finding wrong: is it the sample data, the simulator, an old build, a decision in DESIGN.md? Drop what does not survive.
5. Group by root cause and shared component. Each finding: number, kind, severity (broken, confusing, ugly), cause, screens affected, one picture, the fix, and a place to mark fix, skip or change.
6. Say what you did not or could not check.

The person decides. Do not start fixing until they have marked the findings, unless they told you to go ahead.
