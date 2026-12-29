#!/bin/bash
# Put before and after pictures on a pull request, without committing them.
#   pr-shots.sh <pr number> <before folder> <after folder> [--send]
# Without --send it only makes the pictures and prints what it would post. Needs gh 2.99 or later.
set -euo pipefail
pr="${1:?pull request number}"; before="${2:?before folder}"; after="${3:?after folder}"; send="${4:-}"
here="$(cd "$(dirname "$0")" && pwd)"; out="$(mktemp -d)"; body="$out/body.md"
says="$(python3 "$here/compare.py" "$before" "$after" --pairs "$out")" || true
cd "$out"; shopt -s nullglob; files=()
{ echo "Before on the left, after on the right."; echo; echo '```'; echo "$says"; echo '```'; } > "$body"
for f in *.png; do printf '\n%s\n\n![%s, before and after](./%s)\n' "${f%.png}" "${f%.png}" "$f" >> "$body"; files+=(--attach "./$f"); done
[ ${#files[@]} -gt 0 ] || { echo "$says"; echo "No pair to show." >&2; exit 1; }
if [ "$send" = --send ]; then
  repo="$(cd "$OLDPWD" && gh repo view --json nameWithOwner -q .nameWithOwner)"
  gh pr comment "$pr" -R "$repo" --body-file "$body" "${files[@]}"
else
  cat "$body"; echo; echo "Pictures: $out. Add --send to post."
fi
