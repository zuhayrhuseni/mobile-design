#!/usr/bin/env python3
"""The plugin's hooks. Silent in any project without a mobile-design.json.

start  notes when the session began
edit   after a file is edited: says at once if it wrote a raw style value
stop   before Claude ends its turn: the same check over the whole app (edits made in a shell
       are not seen by `edit`), and whether screens changed since the last screenshot.
       Asks once, then lets the turn end.
"""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent / "lib"))
import project as projects  # noqa: E402
from check_design import Checker  # noqa: E402


def tell(lines):
    """Exit code 2 hands what is on stderr to Claude."""
    print("\n".join(lines), file=sys.stderr)
    return 2


def main():
    event, said = sys.argv[1], json.load(sys.stdin)
    edited = said.get("tool_input", {}).get("file_path") if event == "edit" else None
    project = projects.find(Path(edited).parent if edited else said.get("cwd", "."))
    if not project:
        return 0
    session = "session-" + "".join(c for c in said.get("session_id", "") if c.isalnum() or c == "-")
    if event == "start":
        if not project.stamped(session):  # also fires when a session is resumed or compacted
            project.stamp(session)
        return 0
    if event == "edit":
        try:
            name = Path(edited).resolve().relative_to(project.root).as_posix()
        except ValueError:
            return 0
        new = Checker(project).new_values(only=name)
        return tell(new + ["Use a token. If none fits, add a named one to the tokens file."]) if new else 0
    if said.get("stop_hook_active"):
        return 0
    words = Checker(project).new_values()[:20]
    if words:
        words.append("New raw style values: use tokens before finishing.")
    if project.data.get("require_screenshots", True):
        began = project.stamped(session)
        if not began:  # the plugin was turned on mid-session: count from now
            project.stamp(session)
            began = time.time()
        changed = project.ui_changed_since(max(began, project.stamped("last-shot")))
        if changed:
            words.append("Screens changed with no screenshot since: " + ", ".join(changed[:8]) + ("…" if len(changed) > 8 else ""))
            words.append("Build, take shots with the plugin's scripts/shots.py or scripts/flow.py, open each image and judge it. "
                         "If nothing visible changed, or it cannot be run here, say so plainly to the user instead.")
    return tell(words) if words else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError) as problem:  # a broken config must not stop the work
        print("mobile-design hook: {}".format(problem), file=sys.stderr)
        sys.exit(1)
