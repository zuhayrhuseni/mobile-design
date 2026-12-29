"""An iOS simulator held in known conditions, and put back as it was."""
import hashlib
import json
import os
import subprocess
import time
from pathlib import Path

LARGEST = "accessibility-extra-extra-extra-large"


def simctl(*words, **more):
    return subprocess.run(["xcrun", "simctl"] + list(words), check=more.get("check", True), env=more.get("env"),
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True).stdout.strip()


class Simulator:
    def __init__(self, name, app_id):
        listed = [d for ds in json.loads(simctl("list", "devices", "available", "-j"))["devices"].values() for d in ds]
        found = [d for d in listed if name in (d["udid"], d["name"]) or (name == "booted" and d["state"] == "Booted")]
        if len(found) != 1:
            raise SystemExit("{} simulators match '{}'; give an id from `xcrun simctl list devices`".format(len(found), name))
        self.id, self.app_id = found[0]["udid"], app_id
        simctl("bootstatus", self.id, "-b")

    def __enter__(self):
        self.before = simctl("ui", self.id, "appearance"), simctl("ui", self.id, "content_size")
        simctl("status_bar", self.id, "override", "--time", "9:41", "--batteryState", "charged", "--batteryLevel", "100")
        return self

    def __exit__(self, *_):
        simctl("ui", self.id, "appearance", self.before[0], check=False)
        simctl("ui", self.id, "content_size", self.before[1], check=False)
        simctl("status_bar", self.id, "clear", check=False)

    def look(self, dark, largest):
        simctl("ui", self.id, "appearance", "dark" if dark else "light")
        simctl("ui", self.id, "content_size", LARGEST if largest else "large")

    def install(self, app, fresh=False):
        if fresh:
            simctl("uninstall", self.id, self.app_id, check=False)
        simctl("install", self.id, str(app))

    def launch(self, values):
        env = dict(os.environ, **{"SIMCTL_CHILD_" + k: str(v) for k, v in values.items()})
        simctl("launch", "--terminate-running-process", self.id, self.app_id, env=env)

    def shoot(self, path, least=2.0, most=12.0):
        """Shoots until two shots in a row are the same. False if the screen never held still."""
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        began, last = time.time(), None
        time.sleep(least)
        while True:
            simctl("io", self.id, "screenshot", str(path))
            now = hashlib.sha256(path.read_bytes()).digest()
            if now == last:
                return True
            if time.time() - began > most:
                return False
            last = now
            time.sleep(0.5)
