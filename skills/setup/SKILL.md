---
name: setup
description: Set a mobile project up for the visual feedback loop - write its DESIGN.md from what the app already looks like, its mobile-design.json, the list of today's raw style values, and check the tools. Use when a project has no DESIGN.md or mobile-design.json, or when a design tool is missing.
---

# Set a project up

Ask before installing or paying for anything. Document the app's look; never invent one.

1. **Look first.** Read the app's colours, fonts, sizes and shared components, run it, and photograph its main screens.
2. **DESIGN.md.** If there is none, copy `${CLAUDE_PLUGIN_ROOT}/templates/DESIGN.md` to the project root and fill it from what you saw. Where the app disagrees with itself, list both and ask. Check with `npx @google/design.md lint DESIGN.md`.
3. **Tokens.** Repeated values belong in one tokens file, with not a pixel changed. That is its own pull request.
4. **mobile-design.json.** Copy `${CLAUDE_PLUGIN_ROOT}/templates/mobile-design.json` to the project root and fill it in. The hooks do nothing in a project without it.
5. **Screen states.** For repeatable shots, a debug build reads one environment variable (`state_env`) and opens straight on that screen with sample data. If the app has no such thing, propose it; until then use `-` (a plain launch) and flows.
6. **Today's exceptions.** `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/check_design.py --accept`, once. From then on only new raw values fail. Add the check to the project's own test command.
7. **Tools.** `${CLAUDE_PLUGIN_ROOT}/references/tools.md` has the setup, cost and limits of each. Figma and MobileBuildMCP are optional: copy what is wanted from `${CLAUDE_PLUGIN_ROOT}/config/mcp.optional.json` into the project's `.mcp.json`.
8. **Prove it.** Take one shot with `scripts/shots.py`, open it, and say what you see.

Only the person accepts exceptions later, or a screenshot baseline.
