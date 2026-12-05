"""Check the foundations book's proposed MKTD1 core library against a local export."""

import json
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parent
REQUIRED = {
    "extensionality", "pairs", "functions", "ordinals", "omega", "union",
    "universal-class", "transfinite-recursion", "set-universe", "unordered-set-pair",
}


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def check_target(target, entries):
    if "obligation" in target:
        return [target["obligation"]]
    matches = [e for e in entries if e["name"] == target["entry"]]
    if len(matches) != 1:
        return [f"expected one entry for {target['entry']}, found {len(matches)}"]
    entry, = matches
    problems = []
    for field in ("kernel_ast_unicode", "judgements_unicode", "side_condition_unicode"):
        if entry[field] != target[field]:
            problems.append(f"changed {field}")
    if entry["num"] != target["number"] or entry["kind"] != "Theorem":
        problems.append("catalogue identity changed")
    if entry["status"] != "Verified" or entry["verification"] != "Verified":
        problems.append(f"proof status {entry['status']} / {entry['verification']}")
    if entry["core_only"] is not True or entry["extensions_used"] != []:
        problems.append(f"core-only evidence required (extensions {entry['extensions_used']})")
    for field, allow in (("axioms_used", "allowed_axioms"), ("defs_used", "allowed_definitions")):
        actual = entry[field]
        if not isinstance(actual, list) or not all(isinstance(s, str) for s in actual):
            problems.append(f"invalid {field}")
        else:
            extra = sorted(set(actual) - set(target[allow]))
            if extra:
                problems.append(f"unapproved {field}: {', '.join(extra)}")
    return problems


def main():
    prover = ROOT.parent / "set_theory_prover"
    generated = ROOT.parent / "obeliskproofassistant.github.io" / "generated"
    try:
        subprocess.run([sys.executable, str(prover / "tools/kernel_pass.py"), "validate"],
                       check=True)
        receipt = load(prover / "build/KERNEL_PASS.json")
        if receipt != load(generated / "KERNEL_PASS.json"):
            raise ValueError("the exported certificate differs from the current kernel certificate")
        subprocess.run([sys.executable, str(prover / "tools/kernel_pass.py"),
                        "check-reports", str(generated)], check=True)
        entries = load(generated / "theory_db.json")["entries"]
        targets = load(ROOT / "docs/core_library_targets.json")
        if not REQUIRED.issubset(targets):
            raise ValueError(f"missing release targets: {sorted(REQUIRED - targets.keys())}")
        print(f"MKTD1 core library at {receipt['commit']}")
        blocked = 0
        for topic, target in targets.items():
            issues = check_target(target, entries)
            if issues:
                blocked += 1
                print(f"OPEN {topic} ({target['ticket']}): {'; '.join(issues)}")
            else:
                print(f"PASS {topic} ({target['number']} {target['entry']})")
        print(f"{len(targets) - blocked}/{len(targets)} targets pass")
        return int(bool(blocked))
    except (OSError, KeyError, TypeError, ValueError, subprocess.CalledProcessError) as error:
        print(f"Core library evidence unavailable: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
