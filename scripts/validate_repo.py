"""Validate portable skill layout and authored v3 evaluation coverage (not semantic quality)."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def main():
    errors = []
    paths = sorted(ROOT.glob("skills/*/SKILL.md"))
    dirs = {p.name for p in (ROOT / "skills").iterdir() if p.is_dir()}
    ids = {p.parent.name for p in paths}
    if dirs != ids:
        errors.append(f"missing SKILL.md: {sorted(dirs - ids)}")
    for p in paths:
        raw = p.read_text(encoding="utf-8")
        parts = raw.split("---", 2)
        if len(parts) != 3 or parts[0].strip():
            errors.append(f"{p}: missing frontmatter")
            continue
        name = re.search(r"^name:\s*([^\n]+)", parts[1], re.M)
        desc = re.search(r"^description:\s*(.*(?:\n[ \t]+[^\n]+)*)", parts[1], re.M)
        if not name or name[1].strip() != p.parent.name or not NAME.fullmatch(p.parent.name) or len(p.parent.name) > 64:
            errors.append(f"{p}: invalid name")
        if not desc or not desc[1].strip() or len(desc[1].strip()) > 1024:
            errors.append(f"{p}: invalid description")
        if not parts[2].strip():
            errors.append(f"{p}: empty body")
    cases = json.loads((ROOT / "evals/cases.json").read_text(encoding="utf-8"))
    covered = set()
    for c in cases:
        key = c.get("skill")
        if key not in ids or key in covered or not c.get("prompt") or not c.get("required_behavior"):
            errors.append(f"invalid or duplicate case: {key}")
        covered.add(key)
        path = ROOT / "skills" / str(key) / "SKILL.md"
        if path.is_file() and "## Primary references" not in path.read_text(encoding="utf-8"):
            errors.append(f"{key}: missing references")
    if len(covered) < 14:
        errors.append("missing v3 evaluation coverage")
    for error in errors:
        print(error, file=sys.stderr)
    print(f"{len(paths)} skills; {len(cases)} authored cases; {len(errors)} errors")
    return bool(errors)


if __name__ == "__main__":
    sys.exit(main())
