---
name: build-screen
description: Design and build or change a mobile screen, sheet, component or animation with the full visual loop - research, design system, implement, build, screenshot, critique, refine, verify. Use for any visible UI work in an iPhone app, including fixing a visual bug.
---

# Build a screen

1. **Research.** Read DESIGN.md, the tokens, the components near the screen and the project's lessons. New pattern: use the design-research skill.
2. **Consult the design system.** Say what the person does here and which components you will use. A new screen or a changed layout gets a mockup and an approval first.
3. **Implement** with existing components and tokens. Leave the logic alone.
4. **Build**, one at a time per machine.
5. **Capture** with `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/shots.py` before and after: same phone, same data. Use `scripts/flow.py` for taps and typing.
6. **Critique** with the visual-critique skill. Name specific faults.
7. **Refine**, at most 3 rounds, then show it and ask.
8. **Verify.** The project's tests, the check, both phones, light and dark, largest text, and one screen that should not have changed. `scripts/compare.py` says whether it did.

Two fixes in a row did nothing? Stop guessing. Print the real measurements, or build several variants at once and compare them.

**Pull request:** say why, put what needs a person's eye at the top, show before and after (`scripts/pr-shots.sh` makes them; `--send` posts, so only when the person wants it posted), and say what was not checked. Follow the project's own review rules. Write any correction the person gives you where the project keeps its lessons.
