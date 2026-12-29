# Tools (checked 2026-12-28)

| Tool | Use | Needed | Setup and limits |
|---|---|---|---|
| Xcode + `simctl` | Build, run, screenshot | iOS: required | Free, Mac only |
| Maestro | Taps, journeys, screenshot comparison | Recommended | Java 17+. Docs describe iOS simulators only. `assertScreenshot` passes at 95% by default. `cloud`, `login` and `--analyze` upload |
| GitHub CLI 2.99+ | Screenshots on pull requests | Recommended | `--attach` on `gh pr comment` and `gh pr edit`, 50 files a command |
| Mobbin MCP | Real app screens and flows | Recommended | Pro, Team or Enterprise plan. $45 per 3 months or $120 per year. 60 requests a minute |
| Swift Snapshot Testing | Component look changes | Optional | MIT. Compare on the same simulator that recorded |
| MobileBuildMCP | Build and simulator tools for agents | Optional | MIT. Sends error telemetry to Sentry unless opted out |
| Figma MCP | Read approved designs | If using Figma | Limits depend on seat and plan |
| Playwright | Web apps | Web only | Not evaluated |

## Install
Maestro: `brew tap mobile-dev-inc/tap && brew trust --formula mobile-dev-inc/tap/maestro && brew install mobile-dev-inc/tap/maestro`
- Homebrew refuses if Command Line Tools are old: use the release zip on GitHub and check its SHA-256 against the formula.
- Needs `JAVA_HOME` on Java 17+; if the shell uses an older Java, set it in a small launcher.
- MCP, optional: `claude mcp add maestro -- maestro mcp`

Mobbin: `claude plugin marketplace add mobbin/skills && claude plugin install mobbin@mobbin`, then `/mcp` to sign in.

DESIGN.md: `npx @google/design.md lint DESIGN.md`
