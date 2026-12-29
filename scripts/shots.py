#!/usr/bin/env python3
"""Photographs states of the running app under fixed conditions, one PNG each.

  shots.py <out folder> <state>... [--sim "iPhone 18 Pro"] [--dark] [--largest] [--install]

A state is a value of the environment variable named by `state_env` in mobile-design.json:
the app reads it at launch (debug builds only) and opens straight on that screen.
`-` means launch with no state. The simulator is put back as it was.
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "lib"))
import project as projects  # noqa: E402
from simulator import Simulator  # noqa: E402


def main():
    ask = argparse.ArgumentParser(description="Photograph states of the app.")
    ask.add_argument("out")
    ask.add_argument("states", nargs="+")
    ask.add_argument("--sim", default="booted")
    ask.add_argument("--dark", action="store_true")
    ask.add_argument("--largest", action="store_true")
    ask.add_argument("--install", action="store_true", help="install app_path first")
    ask.add_argument("--config")
    ask.add_argument("--root")
    said = ask.parse_args()
    project = projects.Project(said.config, said.root) if said.config else projects.find()
    if not project:
        raise SystemExit("No {} here or above.".format(projects.CONFIG))
    ios = project.data["ios"]
    end = "-{}-{}.png".format("dark" if said.dark else "light", "largest" if said.largest else "normal")
    with Simulator(said.sim, ios["app_id"]) as sim:
        if said.install:
            sim.install(project.root / ios["app_path"])
        sim.look(said.dark, said.largest)

        def open_at(state):
            sim.launch(dict(ios.get("launch_env", {}), **({} if state == "-" else {ios["state_env"]: state})))

        # The first launch after a change of size or appearance can still draw the old one.
        open_at(said.states[0])
        sim.shoot(Path(said.out) / ".warm-up.png", most=4)
        (Path(said.out) / ".warm-up.png").unlink()
        for state in said.states:
            path = Path(said.out) / (("start" if state == "-" else state) + end)
            open_at(state)
            still = sim.shoot(path)
            print("{}{}".format(path, "" if still else "   (never held still: something on it moves)"))
    project.stamp("last-shot")


if __name__ == "__main__":
    main()
