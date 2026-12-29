# Lessons from real runs

What worked, what failed, and what now enforces it. Universal only: an app's own brand
choices stay in that app. Each entry was seen in a run, not read somewhere. An entry seen in
one app is "tried once"; it becomes a rule in process.md when it holds in a second flow.

## Enforcement
| Principle | What enforces it | Status |
|---|---|---|
| No new one-off style values | A script that lists today's raw values and fails on any new one, run before the tests | Tried once. Caught a planted colour and padding |
| The style document stays valid | `npx @google/design.md lint DESIGN.md`, 0 errors | Tried once |
| A refactor changes no pixels | Before and after builds, same screens, `ffmpeg ... -lavfi psnr` (inf = identical) | Tried once. 17 of 30 pairs identical, 8 invisible, 5 explained by eye |
| Taste is a person's call | A decision table: both sides, a recommendation, the person's answer, then the team's | Tried once |

## Screenshot technique
- Open each state directly (an environment variable naming the screen), so no tapping is needed.
- Start both versions from a fresh install. Leftover app state made one build show an intro the other had already played.
- Wait for the screen to load: 5 s caught a list still loading, 12 s did not. Better: wait for a known element.
- Moving screens (loops, relative times) never match by pixels. Compare by eye, or freeze time and motion.
- Join shots into one sheet (before on top, after below) and look at it once, instead of 30 files.

- Put the pairs on the pull request without committing them (gh 2.99+): `gh pr comment <n> --body-file pr.md --attach ./pair.jpg`. Write `![what it shows](./pair.jpg)` in the body and it becomes the uploaded image. Post the pixel results beside them, and say which screens move.

- A sample state opened directly can lie: one showed a fault the real app doesn't have, and none showed a real one that only appears inside a sheet. Confirm anything about keyboards, sheets or navigation with real taps (Maestro) before reporting it.
- Capture several phones at once, one process each, and join the shots per phone.

## Failure modes
- The simulator window app in Xcode 27 is DeviceHub.app (Xcode.app/Contents/Applications), not Simulator.app. Simulators run hidden unless it is open.
- Hooking a check into the test target, not the app target, keeps ordinary builds unaffected.
- A line-based style check misses a number alone on its line in a longer call.
- A failing test isn't always yours: repeat it several times on the untouched main branch before blaming the change.
- Builds and simulators took about 5 GB. Check free space first; delete your own when low.
- Check the installed version before saying a tool can't do something. `gh` 2.97 couldn't attach images; 2.99 and later can.
- `gh pr create --reviewer a,b` can drop one. Read the reviewers back and add the missing one.
- Sample states can carry old words or miss buttons. Check the real screen's code before calling the words wrong.
- Check each finding against recorded decisions first. If it reverses one, say who decided and when.
- Have a fresh reviewer try to disprove the findings. In the first run it corrected most of 19 and found 4 more, including the most serious one.
- Look at what a step does when nobody touches it. A default that passes (an age picker) is easy to miss in a screenshot.

## Working with the person deciding
- Explain each choice in plain words with one recommendation. Record the answer even when it goes against it.
- A choice can spread (a logo colour also changes the app icon and website). Say so when recording it.

- **A passing tap-through can prove nothing.** A "Save works while typing" flow passed with the keyboard away, because the tool hides it to type. Assert the condition under test (keyboard on screen) before the action, and open the screenshot.
- **Two failed fixes means measure.** Print the real numbers, then compare several variants in one build, instead of one guess per build.
- **The system adds layers you did not draw.** iOS puts a see-through black behind a sheet, which dulled a brand colour on every sheet. Judge what is behind an open sheet, not only the sheet.
