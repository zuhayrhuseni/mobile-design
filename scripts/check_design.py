#!/usr/bin/env python3
"""Fails when a screen writes a NEW raw colour, font, size, space, radius, shadow or
animation instead of a design token.

  check_design.py            check
  check_design.py --accept   list today's raw values as exceptions
  check_design.py --count    how many exceptions each file has
  check_design.py --config path/mobile-design.json [--root folder]

What was raw when the check began is listed in the exceptions file by the text of the line,
so code can move without tripping it, and changing a listed line brings it back. It reads
one line at a time: a value on its own line inside a longer call is missed.
"""
import argparse
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "lib"))
import project as projects  # noqa: E402

# A number that is not 0, and not part of a name (`title2`) or a member (`$0.x`).
NUMBER = re.compile(r"(?<![\w.$])(?!0(?:\.0+)?(?![\d.]))(?:\d+(?:\.\d+)?|\.\d+)(?![\w])")
# The same, but only a part of one: opacity 1 is not a design value.
FRACTION = re.compile(r"(?<![\w.$])0?\.\d*[1-9]")


class Checker:
    def __init__(self, project):
        self.project = project
        adapter, extra = project.adapter, project.data.get("extra_rules", {})
        self.use = project.data.get("tokens", {})
        self.ignore = [re.compile(p) for p in project.data.get("ignore", [])]
        self.rules = {}
        for name in list(adapter["rules"]) + [n for n in extra if n not in adapter["rules"]]:
            both = (adapter["rules"].get(name, {}), extra.get(name, {}))
            self.rules[name] = {kind: [re.compile(self.fill(p)) for part in both for p in part.get(kind, [])]
                                for kind in ("sight", "number_in", "fraction_in")}

    def fill(self, pattern):
        for name, value in self.project.adapter.get("names", {}).items():
            pattern = pattern.replace("{" + name + "}", value)
        return pattern

    @staticmethod
    def argument(line, start):
        """What follows `start`: up to the bracket that closes the call, or a label's own comma."""
        depth = 0
        for at in range(start, len(line)):
            if line[at] in "([{":
                depth += 1
            elif line[at] in ")]}":
                depth -= 1
                if depth < 0:
                    return line[start:at]
            elif line[at] == "," and depth == 0 and line[start - 1] == ":":
                return line[start:at]
        return line[start:]

    def broken(self, line):
        """The rules a line of code breaks."""
        line = re.sub(r'"(?:\\.|[^"\\])*"', '""', line)  # words are not values
        line = re.sub(r"//.*", "", line)
        for pattern in self.ignore:
            line = pattern.sub("", line)
        found = []
        for name, rule in self.rules.items():
            inside = [(p, NUMBER) for p in rule["number_in"]] + [(p, FRACTION) for p in rule["fraction_in"]]
            if any(p.search(line) for p in rule["sight"]) or any(
                value.search(self.argument(line, m.end())) for p, value in inside for m in p.finditer(line)
            ):
                found.append(name)
        return found

    def raw_values(self):
        """((file, rule, text of the line), line number), for every raw value in the app."""
        preview = self.project.adapter.get("preview_starts")
        for path, name in self.project.files():
            in_preview = False
            for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                in_preview = in_preview or bool(preview and line.startswith(preview))
                if not in_preview:
                    for rule in self.broken(line):
                        yield (name, rule, " ".join(line.split())), number
                if line.startswith("}"):
                    in_preview = False

    def allowed(self):
        allowed = Counter()
        if self.project.exceptions.exists():
            for row in self.project.exceptions.read_text(encoding="utf-8").splitlines():
                if row and not row.startswith("#"):
                    name, rule, n, line = row.split("\t", 3)
                    allowed[name, rule, line] = int(n)
        return allowed

    def new_values(self, only=None):
        """What to say about each raw value that is not listed; `only` one file if given."""
        allowed, seen, said = self.allowed(), Counter(), []
        for key, number in self.raw_values():
            seen[key] += 1
            if seen[key] > allowed[key] and only in (None, key[0]):
                name, rule, line = key
                use = self.use.get(rule, "a design token")
                said.append("{}:{}: error: raw {}: use {}, or add a token there: {}".format(self.project.root / name, number, rule, use, line))
        return said


def main():
    ask = argparse.ArgumentParser(description="Fail on new raw style values.")
    ask.add_argument("--config")
    ask.add_argument("--root")
    ask.add_argument("--accept", action="store_true")
    ask.add_argument("--count", action="store_true")
    said = ask.parse_args()
    project = projects.Project(said.config, said.root) if said.config else projects.find()
    if not project:
        print("No {} here or above. The setup skill writes one.".format(projects.CONFIG), file=sys.stderr)
        return 2
    checker = Checker(project)
    counts = Counter(key for key, _ in checker.raw_values())
    if said.accept:
        project.exceptions.write_text("# Raw style values from before the check, or accepted since. Written by check_design.py --accept.\n"
                                      "# file<TAB>rule<TAB>how many<TAB>the line\n"
                                      + "".join("{}\t{}\t{}\t{}\n".format(f, r, n, line) for (f, r, line), n in sorted(counts.items())), encoding="utf-8")
        print("{} raw values listed in {}".format(sum(counts.values()), project.exceptions))
        return 0
    if said.count:
        files = Counter()
        for key, n in counts.items():
            files[key[0]] += n
        for name, n in files.most_common():
            print("{:4} {}".format(n, name))
        return 0
    new = checker.new_values()
    if new:
        print("\n".join(new))
        print("{} new raw style value(s).".format(len(new)))
        return 1
    print("Design check passed: nothing new, {} old raw values left.".format(sum(counts.values())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
