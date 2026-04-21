"""Format a short, clickable summary from Spectral --format json output.

Reads JSON on stdin, reads SPEC + RULESET from env. Called by lint-summary.sh.
Exits 1 if any errors present, 0 otherwise.
"""
import collections
import json
import os
import sys

SEV = {0: "error", 1: "warning", 2: "info", 3: "hint"}
SEV_ORDER = ["error", "warning", "info", "hint"]

spec = os.environ.get("SPEC", "<spec>")
ruleset = os.environ.get("RULESET", "<ruleset>")

raw = sys.stdin.read().strip() or "[]"
try:
    findings = json.loads(raw)
except json.JSONDecodeError:
    findings = []

by_sev = collections.Counter(SEV[f["severity"]] for f in findings)
by_rule = collections.Counter((SEV[f["severity"]], f["code"]) for f in findings)

sev_str = ", ".join(f"{by_sev[s]} {s}" for s in SEV_ORDER if by_sev[s])
mark = "✖" if findings else "✓"
headline = sev_str if sev_str else "none"
print(f"{mark} {spec} — vs {ruleset} ({len(findings)} findings: {headline})")

if not findings:
    sys.exit(0)

print()
print("By rule (top 10):")
for (sev, rule), n in by_rule.most_common(10):
    print(f"  {n:3}× {sev:<8} {rule}")

print()
print("Locations (click to jump):")
for f in findings[:25]:
    loc = f.get("range", {}).get("start", {})
    line = loc.get("line", 0) + 1
    col = loc.get("character", 0) + 1
    msg = f["message"].split(".")[0][:80]
    sev = SEV[f["severity"]]
    code = f["code"]
    print(f"  {spec}:{line}:{col}  {sev:<8} {code:<50} — {msg}")

if len(findings) > 25:
    print(f"  … {len(findings) - 25} more")

sys.exit(1 if by_sev["error"] else 0)
