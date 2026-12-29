# mobile-design

A Claude Code plugin that replaces guessing at a mobile interface with a loop: research, consult the design system, build, photograph the running app, critique, refine, verify. SwiftUI first.

The design knowledge here is general. What makes an app look like itself stays in that app, in its `DESIGN.md` and tokens.

New here? Read [GUIDE.md](GUIDE.md): install, use, lessons and what to read.

## Try it
```
claude plugin marketplace add zuhayrhuseni/mobile-design
claude plugin install mobile-design@mobile-design
```
Restart Claude Code. To try a local copy instead: `claude --plugin-dir <folder>`. Then, in a project: `/mobile-design:setup`. The hooks do nothing in a project without a `mobile-design.json`.

Needs macOS, Xcode with an iOS simulator, and Python 3.9 or later. Maestro (Java 17) for taps; a paid Mobbin plan for references. Both optional. See `references/tools.md`.

## What is in it
| Part | What it does |
|---|---|
| `skills/setup` | Writes DESIGN.md from what the app looks like today, and the config |
| `skills/design-research` | How real apps solve the pattern: the principle, never the look |
| `skills/design-system` | Tokens and shared components first |
| `skills/ui-audit` | Works, follows the rules, looks premium: three separate results |
| `skills/build-screen` | The whole loop for one screen, at most 3 rounds |
| `skills/visual-critique` | A screenshot into faults that can be fixed |
| `hooks/` | After an edit: new raw style values. Before finishing: the same, and screens changed with no screenshot since (asks once) |
| `scripts/check_design.py` | Fails on new raw colours, fonts, sizes, spaces, corners, shadows and motion |
| `scripts/shots.py` | Repeatable screenshots: fixed clock, mode and text size; waits until the screen holds still |
| `scripts/flow.py` | Runs a Maestro flow on a fresh install |
| `scripts/compare.py` | Pixel comparison, against a baseline too; side-by-side pictures |
| `scripts/pr-shots.sh` | Before and after on a pull request. Posts only with `--send` |
| `adapters/` | The raw-value rules for a framework, as data. Another framework needs a new file here, and its own way to take screenshots |
| `.mcp.json` | Mobbin and Maestro. If you already have either, turn one of the two off in `/mcp` |
| `config/mcp.optional.json` | Figma and MobileBuildMCP, to copy into a project |
| `references/` | Process, audit checklist, tools, research, lessons |

## Limits
- The check reads one line at a time. A value on its own line inside a longer call is missed.
- The screenshot rule goes by when files changed, so switching branches can set it off.
- Not tested: a second app, Linux, frameworks other than SwiftUI, the Figma and MobileBuildMCP connections, `pr-shots.sh --send`.

## Tests
`python3 tests/test_plugin.py` and `claude plugin validate .`

## Status
0.1, early: used on one real app. It connects to Mobbin only if you sign in, and sends nothing anywhere else by itself.

## Licence
MIT. See `LICENSE`.
