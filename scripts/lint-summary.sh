#!/usr/bin/env bash
# Short, clickable Spectral lint report.
#
# Usage:
#   bash scripts/lint-summary.sh <spec> [ruleset]
#     ruleset: gapi (default) | basis | mapi | owasp
#
# Example:
#   bash scripts/lint-summary.sh specs/incoming.yaml gapi
#
# Output: one-line headline + top rules + clickable file:line:col locations.
# Any modern terminal (iTerm2, VS Code, Warp) will let you click a location
# to open the file at that line.

set -e

spec="${1:?usage: $0 <spec> [ruleset]}"
ruleset="${2:-gapi}"
ruleset_file="linting/${ruleset}-linter-rules.spectral-v2.12.0.yaml"

if [ ! -f "$ruleset_file" ]; then
  echo "ruleset not found: $ruleset_file" >&2
  exit 2
fi

npx --yes @stoplight/spectral-cli lint "$spec" --ruleset "$ruleset_file" --format json --quiet 2>/dev/null \
  | SPEC="$spec" RULESET="$ruleset" python3 "$(dirname "$0")/lint-summary.py"
