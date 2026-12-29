# Audit checklist

Report three separate results. Passing one never implies the next.

## 1. Works (functional correctness)
Proof: a test or a recorded run.
- Every screen is reachable and has a way back
- Every control does something; the main journey ends in a clear result
- Returning to a screen shows current data
- Empty, loading, error and success states exist; errors say what failed and what to do
- Losing the connection never leaves a blank screen
- Keyboard never hides the field or its button
- State matrix: a row per screen; empty, loading, error, success each marked built, not needed, or missing. Every "missing" is a finding
- Media the first screen needs ships inside the app, so opening offline still looks right (Apple HIG, Onboarding)

## 2. Follows the rules (design-system compliance and accessibility)
Proof: a check or a measurement.
- Colours, type, spacing, radii and motion come from tokens
- Existing components used where one fits
- Tap areas 44x44 pt or more; normal text contrast 4.5:1 or more
- Text can grow about 200% (Apple HIG, Accessibility); long names (25+ characters) don't break layout
- Text up to 17pt needs 4.5:1; 18pt and up, or bold, needs 3:1 (Apple HIG)
- One filled button a screen. Two means the screen has two jobs
- VoiceOver names every control; Reduce Motion respected
- Nothing under the clock, Dynamic Island, home bar

## 3. Looks premium (subjective quality)
Proof: a judgement with a reason and a reference. A person decides.
- One focal point and one main action
- Related things sit together; spacing feels deliberate
- Few sizes and weights; one icon family
- No needless cards, nested cards, headings, captions, gradients, glows
- Images look real, not generated or stock; copy sounds like a person
- Motion is short, spring-based, ends still; haptics mark moments, never scrolling

## Findings
Group by root cause and shared component, not by screen. Each one:
- Number, kind (works / rules / premium), severity (broken, confusing, ugly)
- Root cause, and the shared component or token to change
- Every screen affected, with one representative screenshot
- Rule broken, or reference and reason
- Proposed fix, and fix / skip / change
