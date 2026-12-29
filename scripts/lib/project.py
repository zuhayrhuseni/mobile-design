"""What every script shares: the project's mobile-design.json, and where to keep notes."""
import hashlib
import json
import os
import re
import tempfile
from pathlib import Path

CONFIG = "mobile-design.json"
PLUGIN = Path(__file__).resolve().parents[2]


class Project:
    def __init__(self, config, root=None):
        self.config_file = Path(config).resolve()
        self.root = Path(root).resolve() if root else self.config_file.parent
        self.data = json.loads(self.config_file.read_text(encoding="utf-8"))
        self.adapter = json.loads((PLUGIN / "adapters" / (self.data.get("framework", "swiftui") + ".json")).read_text(encoding="utf-8"))
        self.source = self.root / self.data["source"]
        self.skip = tuple(self.data.get("skip", []))
        self.exceptions = self.root / self.data.get("exceptions", "design-exceptions.txt")

    def files(self):
        """The app's source files, except the skipped ones (tokens, generated code)."""
        for path in sorted(self.source.rglob(self.adapter["files"])):
            name = path.relative_to(self.root).as_posix()
            if not name.startswith(self.skip):
                yield path, name

    def ui_changed_since(self, when):
        """Files that draw something and were written after `when`."""
        ui = re.compile(self.adapter["ui"], re.M)
        return [name for path, name in self.files()
                if path.stat().st_mtime > when and ui.search(path.read_text(encoding="utf-8", errors="replace"))]

    def notes(self):
        """A folder for this project's stamps, outside the project."""
        key = hashlib.sha256(str(self.root).encode()).hexdigest()[:16]
        folder = Path(tempfile.gettempdir()) / "mobile-design-{}".format(os.getuid()) / key
        folder.mkdir(parents=True, exist_ok=True, mode=0o700)
        return folder

    def stamp(self, name):
        (self.notes() / name).touch()

    def stamped(self, name):
        file = self.notes() / name
        return file.stat().st_mtime if file.exists() else 0


def find(start="."):
    """The project `start` is in, or None when no mobile-design.json is above it."""
    here = Path(start).resolve()
    for folder in [here] + list(here.parents):
        if (folder / CONFIG).is_file():
            return Project(folder / CONFIG)
    return None
