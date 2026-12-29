# Mobile design with Claude Code: the short guide

## The idea
Left alone, an AI guesses at design from code, and it looks like it. So give it three things: your brand in writing, real apps to learn from, and screenshots of the running app to check itself against.

The loop, for every screen:
1. **Research:** how do real apps solve this?
2. **Design system:** read DESIGN.md, reuse what exists
3. **Build** it and run it
4. **Screenshot** it, before and after
5. **Critique** the picture, fix, repeat. At most 3 rounds, then a person decides

## Install (about 5 minutes, plus downloads)
You need a Mac, Xcode with an iPhone simulator, Python 3.9 or later, and Claude Code.

1. In the terminal:
   ```
   claude plugin marketplace add zuhayrhuseni/mobile-design
   claude plugin install mobile-design@mobile-design
   ```
2. Restart Claude Code.
3. Optional, Maestro, which taps through the app for you. It needs Java 17 or later:
   ```
   brew tap mobile-dev-inc/tap
   brew trust --formula mobile-dev-inc/tap/maestro
   brew install mobile-dev-inc/tap/maestro
   ```
4. Optional, Mobbin, a library of real app screens. It needs a paid plan. Type `/mcp` in Claude Code to sign in.

Without 3 or 4, `/mcp` shows that one as not connected. The rest still works.

To get updates later:
```
claude plugin marketplace update mobile-design
claude plugin update mobile-design@mobile-design
```

## Use
Ask in plain words and the right skill loads, or type its name:

| Type | When |
|---|---|
| `/mobile-design:setup` | Once per app. Writes DESIGN.md from how the app looks today, and the config |
| `/mobile-design:design-research` | "How do other apps do this?" |
| `/mobile-design:build-screen` | A new screen, a change, or a visual bug |
| `/mobile-design:visual-critique` | "Something looks off here" |
| `/mobile-design:ui-audit` | Check a whole app or flow |
| `/mobile-design:design-system` | Colours, type, spacing, components |

After setup, two things run by themselves: a check for hand-written colours and sizes, and a reminder to take a screenshot when a screen changed.

## What we learned the hard way
- Judge the screenshot, not the code. Open it at full size: cut-off edges hide in small pictures.
- Say what is wrong exactly. "The caption is 6 points nearer the field than its button" gets fixed; "feels off" doesn't.
- Fix the shared piece, not each screen.
- Copy how an app solves a problem, never how it looks.
- Try the small phone, Dark, the largest text, and with the keyboard up.
- See-through black over a brand colour dulls it. iOS puts some behind every sheet.
- A passing test can prove nothing. Check that the picture shows the thing you were testing.
- Two fixes that did nothing? Stop guessing and measure.
- Write every decision down in DESIGN.md, with who and when.

## Read these, in this order
1. [Improving frontend design through skills](https://claude.com/resources/articles/improving-frontend-design-through-skills): why "make it nice" fails and what to say instead
2. [The screenshot loop](https://getquare.com/guides/claude-code/screenshot-loop/): build, look, fix, stop
3. [DESIGN.md](https://github.com/google-labs-code/design.md): the format for writing your brand down
4. [Apple's Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/): start with Accessibility and Onboarding
5. [Design context for AI](https://www.figma.com/resource-library/design-context-ai/): what to tell an AI before it designs

Look up when needed: [Mobbin skills](https://github.com/mobbin/skills), [Maestro with Claude](https://docs.maestro.dev/get-started/maestro-mcp), [mobile-taste](https://github.com/obatried/mobile-taste) (audit ideas), [Swift snapshot testing](https://github.com/pointfreeco/swift-snapshot-testing), [how skills work](https://code.claude.com/docs/en/skills). Notes on all of them: `references/research.md`.

## Limits
SwiftUI iPhone apps only for now. It has been used on one real app. The plugin never posts pictures unless told to, and never use `maestro cloud`: it uploads.
