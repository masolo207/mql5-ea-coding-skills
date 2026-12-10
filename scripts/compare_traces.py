"""Strict CSV comparison using unique caller-defined logical keys; no implicit tolerances."""
import argparse
import csv
import json
import sys
from pathlib import Path


def load(path, keys):
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames or []
        if not fields or len(fields) != len(set(fields)) or not set(keys) <= set(fields):
            raise ValueError(f"{path}: missing keys or invalid header")
        rows = {}
        for line, row in enumerate(reader, 2):
            if None in row or any(v is None for v in row.values()):
                raise ValueError(f"{path}:{line}: malformed row")
            key = tuple(row[k] for k in keys)
            if not all(key) or key in rows:
                raise ValueError(f"{path}:{line}: empty or duplicate key {key}")
            rows[key] = row
        return fields, rows


def compare(left, right, keys, ignore=()):
    if not keys or len(set(keys)) != len(keys) or set(keys) & set(ignore):
        raise ValueError("keys must be unique, nonempty and not ignored")
    lf, a = load(left, keys)
    rf, b = load(right, keys)
    if not set(ignore) <= (set(lf) | set(rf)):
        raise ValueError("unknown ignored field")
    fields = sorted(set(lf) - set(keys) - set(ignore))
    if set(fields) != set(rf) - set(keys) - set(ignore):
        raise ValueError("nonignored schemas differ")
    # Preserve left file order; caller must sort by event time for causal diagnosis.
    differences = []
    for key in dict.fromkeys([*a, *b]):
        if key not in a or key not in b:
            differences.append({"key": key, "kind": "missing_left" if key not in a else "missing_right"})
        else:
            changes = {f: [a[key][f], b[key][f]] for f in fields if a[key][f] != b[key][f]}
            if changes:
                differences.append({"key": key, "kind": "changed", "fields": changes})
    # Same logical keys but changed order is also significant for a replay.
    order_equal = list(a) == list(b)
    return {"left_rows": len(a), "right_rows": len(b), "order_equal": order_equal,
            "difference_count": len(differences), "first_difference_in_input_order": differences[0] if differences else None,
            "equal": not differences and order_equal}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("left")
    parser.add_argument("right")
    parser.add_argument("--key", required=True, action="append")
    parser.add_argument("--ignore", action="append", default=[])
    args = parser.parse_args()
    try:
        result = compare(args.left, args.right, args.key, args.ignore)
    except (OSError, ValueError, csv.Error) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return 0 if result["equal"] else 1


if __name__ == "__main__":
    sys.exit(main())
