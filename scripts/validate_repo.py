"""Validate portable skill layout and authored v3/v4 evaluation coverage (not semantic quality)."""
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
    required_ml = {"native-ml-mql5", "ml-rolling-window-training", "ml-feature-engineering", "ml-trade-labeling", "ml-knn-pattern-matching", "ml-logistic-regression", "ml-ridge-regression", "ml-decision-forest", "ml-neural-network-training", "ml-regime-detection", "ml-model-validation", "ml-model-drift-retraining", "ml-strategy-tester-integration"}
    if len(covered - required_ml) < 14:
        errors.append("missing v3 evaluation coverage")
    if required_ml - covered:
        errors.append(f"missing native ML cases: {sorted(required_ml - covered)}")
    for key in sorted(required_ml & ids):
        raw = (ROOT / "skills" / key / "SKILL.md").read_text(encoding="utf-8")
        for heading in ("## Acceptance", "## Primary references", "## Adversarial check"):
            if heading not in raw and not (heading == "## Acceptance" and "## Tests and acceptance" in raw):
                errors.append(f"{key}: missing {heading}")
    for c in cases:
        if c.get("status") not in {"not-run", "pass", "fail"}:
            errors.append(f"invalid evaluation status: {c.get('skill')}")
    for error in errors:
        print(error, file=sys.stderr)
    print(f"{len(paths)} skills; {len(cases)} authored cases; {len(errors)} errors")
    return bool(errors)


if __name__ == "__main__":
    sys.exit(main())
