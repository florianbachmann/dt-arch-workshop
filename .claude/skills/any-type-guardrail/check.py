#!/usr/bin/env python3
"""Scan an OpenAPI spec for "Any" type usage. Exit 1 if violations found."""
import sys
try:
    import yaml
except ImportError:
    sys.exit("pyyaml not installed. Run: pip install -r .claude/skills/any-type-guardrail/requirements.txt")

SCHEMA_KEYS = {"schema", "items", "not", "additionalProperties"}
SCHEMA_LISTS = {"allOf", "anyOf", "oneOf"}
hits = []

def ptr(parts):
    return "/" + "/".join(p.replace("~", "~0").replace("/", "~1") for p in parts)

def check_schema(node, path):
    if not isinstance(node, dict):
        return
    if node == {}:
        hits.append((ptr(path), "empty schema `{}`"))
        return
    ap = node.get("additionalProperties", None)
    untyped_ap = ap is None or ap is True or ap == {}
    if node.get("type") == "object" and "properties" not in node and "$ref" not in node and untyped_ap:
        hits.append((ptr(path), "`type: object` with no properties and no typed additionalProperties"))
    if ap is True or ap == {}:
        hits.append((ptr(path), "`additionalProperties: true` / `{}`"))

def walk(node, path, in_schema=False):
    if isinstance(node, dict):
        if in_schema:
            check_schema(node, path)
        for k, v in node.items():
            child_is_schema = in_schema and k == "properties"
            if k in SCHEMA_KEYS or (in_schema and k in ("properties",)):
                if k == "properties" and isinstance(v, dict):
                    for pk, pv in v.items():
                        walk(pv, path + ["properties", pk], True)
                else:
                    walk(v, path + [k], True)
            elif k in SCHEMA_LISTS and isinstance(v, list):
                for i, item in enumerate(v):
                    walk(item, path + [k, str(i)], True)
            elif k == "schemas" and path[-1:] == ["components"] and isinstance(v, dict):
                for sk, sv in v.items():
                    walk(sv, path + ["schemas", sk], True)
            else:
                walk(v, path + [k], False)
    elif isinstance(node, list):
        for i, item in enumerate(node):
            walk(item, path + [str(i)], in_schema)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("usage: check.py <spec.yaml>", file=sys.stderr); sys.exit(2)
    with open(sys.argv[1]) as f:
        walk(yaml.safe_load(f), [], False)
    for p, why in hits:
        print(f"{p}\n    {why}")
    print(f"\n{len(hits)} violation(s)" if hits else "clean — no Any-type usage found")
    sys.exit(1 if hits else 0)
