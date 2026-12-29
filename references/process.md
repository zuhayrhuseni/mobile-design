# Process

## Principles
1. Start from real shipped apps. Take the principle, never the look.
2. The project's brand wins over any reference.
3. Write rules once: DESIGN.md explains, design tokens in code enforce.
4. Judge the running app. A screenshot is the evidence, not the code.
5. At most 3 fix rounds per screen, then a person decides.
6. Fix shared components first.
7. People approve taste.

## Once per app
1. Document the existing look in DESIGN.md. Document, don't invent.
2. List missing or conflicting rules for a person to decide.
3. Move repeated values into tokens, with identical pixels.
4. Add a local check that fails on new one-off values; list today's exceptions.
5. Audit (see audit-checklist.md). Mark each finding fix, skip or change.

## Per screen or feature
1. Load DESIGN.md, tokens and existing components.
2. Name the journey and the one thing the user needs to do.
3. Unfamiliar pattern: study 4 to 8 real screens.
4. Mock up anything new; get approval.
5. Build from existing components. Keep production logic intact.
6. Run the app and reach the screen, with real taps where feel matters.
7. Screenshot under fixed conditions, score, fix, repeat (max 3 rounds).
8. A person approves the baseline. Write down the lesson.

## Fixed screenshot conditions
- Same simulator and OS version; same sample data; no live content
- `xcrun simctl status_bar <device> override --time 9:41 --batteryState charged --batteryLevel 100`
- One big and one small phone; light and dark; normal and largest text
- The screen inside its real container: tab bar, scroll view, keyboard
- Delete shots once judged; keep only those used by a finding, open PR or baseline

## Pull requests
One journey per PR. Say why, flag what a person must decide, show before and after with the same device and settings, attached with `gh pr comment --attach` (never committed), with the pixel comparison beside them.

## Chats
Lead sets order. Designer audits and mocks up. Engineer builds approved fixes only. Reviewer is fresh and hasn't seen the engineer's reasoning. One-page brief each; details in files, short messages. One iOS build at a time per Mac.
