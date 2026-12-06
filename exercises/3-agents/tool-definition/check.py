"""Checks for exercise 3-agents/tool-definition. Reads tool.json; no model is called."""
from __future__ import annotations

import json
import re
from pathlib import Path

TYPES = {"string": str, "integer": int, "number": (int, float), "boolean": bool, "object": dict, "array": list}


def validate(schema: dict, value: dict) -> str | None:
    """A tiny JSON Schema check (required keys and property types), enough to see what the model may send."""
    if not isinstance(value, dict):
        return "input must be an object"
    for key in schema.get("required", []):
        if key not in value:
            return f"missing required `{key}`"
    for key, item in value.items():
        spec = schema.get("properties", {}).get(key)
        if spec is None:
            continue
        expected = TYPES.get(spec.get("type"))
        if expected and (not isinstance(item, expected) or (expected is int and isinstance(item, bool))):
            return f"`{key}` must be {spec.get('type')}"
    return None


def check(folder: Path) -> list[tuple[bool, str]]:
    path = folder / "tool.json"
    if not path.is_file():
        return [(False, "tool.json not found")]
    try:
        tool = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [(False, f"tool.json is not valid JSON: line {exc.lineno}, {exc.msg}")]
    if not isinstance(tool, dict):
        return [(False, "tool.json must be one JSON object")]
    results = []

    extra = sorted(set(tool) - {"name", "description", "input_schema"})
    results.append((not extra, "only name, description and input_schema at the top" if not extra else
                    f"remove {', '.join(extra)}; this exercise uses the Anthropic format (`input_schema`, "
                    "not `parameters`)"))

    name = tool.get("name", "")
    results.append((name == "list_files", "name is list_files" if name == "list_files"
                    else f"name the tool list_files (got {name!r}); names use letters, numbers and _ only"))

    words = len(str(tool.get("description", "")).split())
    desc = str(tool.get("description", "")).lower()
    good_desc = words >= 20 and "todo" not in desc
    results.append((good_desc, f"description has {words} words" if good_desc else
                    f"description has {words} words; say what it returns, when to use it and its limits "
                    "(20 or more)"))
    says_when = bool(re.search(r"\buse (it|this)\b|\bwhen\b", desc))
    results.append((says_when, "description says when to use the tool" if says_when
                    else "add when to use it, for example \"Use it when you do not know the file name.\""))

    schema = tool.get("input_schema", {})
    props = schema.get("properties", {}) if isinstance(schema, dict) else {}
    shape = isinstance(schema, dict) and schema.get("type") == "object" and isinstance(props, dict) and props
    results.append((bool(shape), "input_schema is an object with properties" if shape
                    else "input_schema needs \"type\": \"object\" and at least one property"))

    undocumented = [k for k, v in props.items() if not (isinstance(v, dict) and v.get("type") and v.get("description"))]
    results.append((bool(props) and not undocumented, "every property has a type and a description"
                    if props and not undocumented else
                    f"give every property a type and a description: {', '.join(undocumented) or 'add properties'}"))

    required = schema.get("required", []) if isinstance(schema, dict) else []
    unknown = [k for k in required if k not in props] if isinstance(required, list) else ["(not a list)"]
    has_path = isinstance(props.get("path"), dict) and props["path"].get("type") == "string" and "path" in required
    results.append((has_path and not unknown, "path is a required string" if has_path and not unknown else
                    "add a `path` property of type string and list it in `required`"
                    + (f"; `required` names unknown properties: {', '.join(unknown)}" if unknown else "")))

    limits = [k for k, v in props.items() if isinstance(v, dict) and v.get("type") == "integer"]
    results.append((bool(limits), f"output can be limited with {limits[0]}" if limits else
                    "add an integer property such as `max_results`, so a big folder cannot flood the context"))

    if shape and has_path:
        calls = [({"path": "docs"}, True), ({}, False), ({"path": 3}, False)]
        wrong = [c for c, ok in calls if (validate(schema, c) is None) != ok]
        results.append((not wrong, "the schema accepts {\"path\": \"docs\"} and rejects {} and {\"path\": 3}"
                        if not wrong else f"the schema gives the wrong verdict for {wrong}"))
    else:
        results.append((False, "sample calls: fix the schema first"))
    return results
