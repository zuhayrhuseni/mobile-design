#!/usr/bin/env python3
"""Taps through the real app with Maestro and keeps its screenshots. Local only.

  flow.py <flow> [--sim "iPhone SE (3rd generation)"] [--out folder] [--dark] [--largest]

Flows are in the folder named by `flows` in mobile-design.json. A flow's `# env: A=1 B=2` line
is what the app starts with (Maestro cannot set it). The app is installed fresh each time.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "lib"))
import project as projects  # noqa: E402
from simulator import Simulator  # noqa: E402


def main():
    ask = argparse.ArgumentParser(description="Run a Maestro flow on a simulator.")
    ask.add_argument("flow")
    ask.add_argument("--sim", default="booted")
    ask.add_argument("--out", default=".mobile-design/flows")
    ask.add_argument("--dark", action="store_true")
    ask.add_argument("--largest", action="store_true")
    ask.add_argument("--config")
    ask.add_argument("--root")
    said = ask.parse_args()
    project = projects.Project(said.config, said.root) if said.config else projects.find()
    if not project:
        raise SystemExit("No {} here or above.".format(projects.CONFIG))
    ios = project.data["ios"]
    flow = project.root / project.data["flows"] / (said.flow + ".yaml")
    env = re.search(r"^# env: *(.*)$", flow.read_text(encoding="utf-8"), re.M)
    values = dict(pair.split("=", 1) for pair in env.group(1).split()) if env else {}
    with Simulator(said.sim, ios["app_id"]) as sim:
        sim.look(said.dark, said.largest)
        sim.install(project.root / ios["app_path"], fresh=True)
        sim.launch(dict(ios.get("launch_env", {}), **values))
        Path(said.out).mkdir(parents=True, exist_ok=True)
        done = subprocess.run(["maestro", "--device", sim.id, "test", "--test-output-dir", said.out, str(flow)], stdin=subprocess.DEVNULL)
    if done.returncode == 0:
        project.stamp("last-shot")
    return done.returncode


if __name__ == "__main__":
    sys.exit(main())
