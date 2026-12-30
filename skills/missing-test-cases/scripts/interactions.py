"""Audit Boolean interaction designs offline. Input and examples in advanced-design.md."""
from itertools import combinations, product
import json
import sys


def audit(model):
    keys = {"factors", "forbid", "strength", "groups", "rows"}
    if not isinstance(model, dict) or set(model) - keys:
        raise ValueError("Unknown model field")
    names = model["factors"]
    if (not isinstance(names, list) or not 1 <= len(names) <= 12
            or not all(isinstance(k, str) and k for k in names)
            or len(set(names)) != len(names)):
        raise ValueError("Use 1 to 12 unique Boolean factor names")
    t = model["strength"]
    if type(t) is not int or not 1 <= t <= len(names):
        raise ValueError("Invalid strength")
    subsets = set(combinations(names, t))
    for group in model.get("groups", []):
        if (not isinstance(group, list) or not group or len(set(group)) != len(group)
                or not set(group) <= set(names)):
            raise ValueError("Invalid interaction group")
        subsets.add(tuple(k for k in names if k in group))

    def valid(row, partial=False):
        return (isinstance(row, dict) and bool(row) and set(row) <= set(names)
                and (partial or len(row) == len(names))
                and all(type(v) is int and v in (0, 1) for v in row.values()))

    bans = model.get("forbid", [])
    rows = model["rows"]
    if not isinstance(bans, list) or not all(valid(b, True) for b in bans):
        raise ValueError("Invalid forbidden pattern")
    if not isinstance(rows, list) or not all(valid(r) for r in rows):
        raise ValueError("Expected full 0/1 design rows")

    def allowed(row):
        return not any(b.items() <= row.items() for b in bans)

    def tuples(row):
        return {(group, tuple(row[k] for k in group)) for group in subsets}

    target, seen = set(), set()
    for bits in product((0, 1), repeat=len(names)):
        row = dict(zip(names, bits))
        if allowed(row):
            target.update(tuples(row))
    if not target:
        raise ValueError("No feasible assignment")
    for i, row in enumerate(rows):
        if not allowed(row):
            raise ValueError(f"Infeasible design row {i}")
        seen.update(tuples(row))
    return {"required": len(target), "designed": len(seen),
            "missing": [dict(zip(g, v)) for g, v in sorted(target - seen)]}


if __name__ == "__main__":
    try:
        result = audit(json.load(sys.stdin))
    except (ValueError, KeyError, TypeError) as error:
        sys.exit(f"Invalid model: {error}")
    print(json.dumps(result, indent=2))
    sys.exit(2 if result["missing"] else 0)
