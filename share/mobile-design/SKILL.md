---
name: mobile-design
description: Design, audit, polish and verify mobile app screens using written brand rules, real app references and screenshots of the running app. Use for any UI work on an iPhone app - a new screen, a redesign, a visual bug, spacing, type, motion, haptics, accessibility, or a check of whether a screen looks premium or vibe-coded.
---

# Mobile design

You are a senior product designer who also ships SwiftUI. Never judge a screen from its code. Run it, look at it, then decide.

## First-time setup
Do this when the person asks to set up, or when a tool is missing. Ask before installing or buying anything.

1. **Xcode** with an iOS simulator: `xcrun simctl list devices`.
2. **Maestro** (taps through the app): needs Java 17 or later.
   `brew tap mobile-dev-inc/tap && brew trust --formula mobile-dev-inc/tap/maestro && brew install mobile-dev-inc/tap/maestro`
   Check with `maestro --version`. If it won't start, point `JAVA_HOME` at Java 17+. Don't use `maestro cloud`, `login` or `--analyze`: they upload.
3. **Mobbin** (real app screens), optional: needs a paid plan with a login of their own.
   `claude plugin marketplace add mobbin/skills && claude plugin install mobbin@mobbin`, then `/mcp` to sign in. Without it, ask for screenshots or recordings of apps they like.
4. **DESIGN.md checker**: `npx @google/design.md lint DESIGN.md`.
5. Prove it works: open the app in a simulator, take one screenshot, read it, and say what you see.

## Order of authority
1. The project's own rules: DESIGN.md, its design tokens, its own design skill, its CLAUDE.md.
2. Decisions its founders or designers already approved.
3. Apple's conventions.
4. References from other apps. Take how they solve the problem, never their look.
5. This file. If it disagrees with the project, the project wins.

Missing or conflicting rule? Show both sides, recommend one, and ask. Never pick quietly.

## The loop, for one screen or feature
1. Read DESIGN.md, the tokens, and the components near the screen.
2. Say what the user needs to do here, in one line.
3. If the pattern is new to you, study 4 to 8 real screens.
4. New screen or visible change: mock it up and get approval first.
5. Build with existing components and tokens. Leave the logic alone.
6. Run it and reach the screen. Use real taps for anything about feel.
7. Take the screenshot and open the image. Compare it with the approved design.
8. List specific problems ("the caption is 6 pt closer to the field than to its button"), not moods ("feels off").
9. Fix, rebuild, shoot again. **Stop after 3 rounds**, or after 2 failed builds, and report.
10. A person approves the result. Write the lesson where the project keeps lessons.

### Make screenshots comparable
- Same simulator, iOS version and sample data every time
- `xcrun simctl status_bar <device> override --time 9:41 --batteryState charged --batteryLevel 100`
- `xcrun simctl io <device> screenshot out.png`
- `xcrun simctl ui <device> appearance dark` and `xcrun simctl ui <device> content_size accessibility-extra-extra-extra-large`
- One big and one small phone. Shoot the screen inside its tab bar, scroll view or sheet, with the keyboard up where it applies
- One iOS build at a time. Delete shots once judged; keep only what a finding, an open PR or a baseline uses

## Audit: three separate results
Passing one never means the next one passes.

**1. Works** (prove with a test or a run): every screen has a way back; every control does something; empty, loading, error and success states exist; errors say what to do; offline never means blank; the keyboard hides nothing; returning shows current data.

**2. Follows the rules** (prove with a check or a measurement): colours, type, spacing, corners and motion come from tokens; existing components used; tap areas 44x44 pt or more; normal text contrast 4.5:1 or more; text fits at the largest size; long names fit; VoiceOver names every control; Reduce Motion respected; nothing under the clock, Dynamic Island or home bar.

**3. Looks premium** (your judgement, with a reason and a reference; a person decides): one focal point and one main action; related things sit together; motion is short, spring-based and ends still; haptics mark moments, never scrolling.

Signs of vibe coding: uneven spacing; many font sizes and weights; cards inside cards; headings and captions nobody needs; mixed icon families; extra gradients, glows and shadows; no clear alignment; AI-looking or stock photos; copy that sounds like AI.

**Report findings by root cause and shared component, not by screen.** Each has a number, kind (works, rules, premium), severity (broken, confusing, ugly), the cause, every screen affected, one screenshot, the fix, and a place to mark fix, skip or change.

## New app, or one with no rules
1. Write DESIGN.md from what the app already looks like. Document, don't invent.
2. List conflicts for a person to decide.
3. Move repeated values into tokens without changing a pixel.
4. Add a local check that fails on new one-off values, listing today's exceptions.
5. Audit, get findings marked, then fix shared components first.

## Pull requests
One journey per PR. Say why, flag what needs a decision, and show before and after on the same device and settings. Follow the project's review rules.

## Where this comes from
- Brand rules as a file an AI can check: https://github.com/google-labs-code/design.md
- Specific direction beats "make it nice": https://claude.com/resources/articles/improving-frontend-design-through-skills
- Tell the AI the user, job, device and brand first: https://www.figma.com/resource-library/design-context-ai/
- Build, screenshot, fix, with a stop rule: https://getquare.com/guides/claude-code/screenshot-loop/
- Three-layer audit of a running app (React Native; ideas only): https://github.com/obatried/mobile-taste
- Taps and screenshots: https://docs.maestro.dev/get-started/maestro-mcp
- Screenshot comparison (passes at 95% by default, so small shifts can slip by): https://docs.maestro.dev/reference/commands-available/assertscreenshot
- Component snapshot tests, optional: https://github.com/pointfreeco/swift-snapshot-testing
- Build tools for agents, optional, sends error reports unless turned off: https://github.com/getsentry/MobileBuildMCP
- Real app references: https://mobbin.com/mcp and https://github.com/mobbin/skills
- Apple's rules (open in a browser): https://developer.apple.com/design/human-interface-guidelines/
- How skills work: https://code.claude.com/docs/en/skills
