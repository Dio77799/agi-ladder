"""Shared helpers: read the repo content (levels, prompts, skills, awesome) into plain Python data."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO_URL = "https://github.com/Dio77799/agi-ladder"
BLOB = REPO_URL + "/blob/main/"
TREE = REPO_URL + "/tree/main/"
LEVEL_NAMES = {1: "Chatbots", 2: "Reasoners", 3: "Agents", 4: "Innovators", 5: "Organizations"}


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8").replace("\r\n", "\n")


def split_front_matter(text: str) -> tuple[dict, str]:
    """Parse a small YAML subset: `key: value`, `key: [a, b]` and one nested level (`metadata:` + indented keys)."""
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---", 4)
    if end == -1:
        return {}, text
    block, body = text[4:end], text[end + 4:].lstrip("\n")
    data: dict = {}
    parent = None
    for line in block.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        nested = line.startswith((" ", "\t"))
        key, _, value = line.strip().partition(":")
        value = value.strip()
        if value.startswith("[") and value.endswith("]"):
            value = [v.strip().strip("\"'") for v in value[1:-1].split(",") if v.strip()]
        elif isinstance(value, str):
            value = value.strip("\"'")
        if nested and parent is not None:
            data[parent][key] = value
        elif value == "":
            data[key] = {}
            parent = key
        else:
            data[key] = value
            parent = None
    return data, body


def section(body: str, heading: str) -> str:
    """Text under a `## heading` until the next `## `."""
    match = re.search(rf"^## {re.escape(heading)}\s*\n(.*?)(?=^## |\Z)", body, re.S | re.M)
    return match.group(1).strip() if match else ""


def first_code_block(text: str) -> str:
    match = re.search(r"```[a-z]*\n(.*?)```", text, re.S)
    return match.group(1).rstrip() if match else text.strip()


def levels() -> list[dict]:
    out = []
    for folder in sorted((ROOT / "levels").iterdir()):
        readme = folder / "README.md"
        if not readme.is_file():
            continue
        text = read(readme)
        number = int(folder.name.split("-", 1)[0])
        tagline = re.search(r"^> (.+)$", text, re.M)
        lessons = re.findall(r"^### (\d+\.\d+) (.+)$", text, re.M)
        out.append({
            "number": number,
            "name": LEVEL_NAMES.get(number, folder.name),
            "tagline": re.sub(r"\*\*(.+?)\*\*", r"\1", tagline.group(1)) if tagline else "",
            "lessons": [{"id": i, "title": t} for i, t in lessons],
            "path": f"levels/{folder.name}/",
            "url": TREE + f"levels/{folder.name}",
        })
    return out


def prompts() -> list[dict]:
    out = []
    for path in sorted((ROOT / "prompts").glob("*.md")):
        if path.name == "README.md":
            continue
        meta, body = split_front_matter(read(path))
        out.append({
            "file": path.name,
            "title": meta.get("title", ""),
            "level": int(meta["level"]) if str(meta.get("level", "")).isdigit() else 0,
            "tags": meta.get("tags", []) if isinstance(meta.get("tags"), list) else [],
            "summary": meta.get("summary", ""),
            "prompt": first_code_block(section(body, "Prompt")),
            "example": section(body, "Example"),
            "url": BLOB + f"prompts/{path.name}",
            "_meta": meta,
            "_body": body,
        })
    return out


def skills() -> list[dict]:
    out = []
    for path in sorted((ROOT / "skills").glob("*/SKILL.md")):
        text = read(path)
        meta, body = split_front_matter(text)
        level = meta.get("metadata", {}).get("level", "") if isinstance(meta.get("metadata"), dict) else ""
        out.append({
            "folder": path.parent.name,
            "name": meta.get("name", ""),
            "description": meta.get("description", ""),
            "level": int(level) if str(level).isdigit() else 0,
            "content": text,
            "url": TREE + f"skills/{path.parent.name}",
            "_meta": meta,
        })
    return out


def awesome() -> list[dict]:
    text = read(ROOT / "awesome" / "README.md")
    out, current = [], None
    for line in text.splitlines():
        heading = re.match(r"^## (.+)$", line)
        if heading:
            current = {"section": heading.group(1).strip(), "items": []}
            out.append(current)
            continue
        item = re.match(r"^- \[(.+?)\]\((https?://[^)]+)\):\s*(.+)$", line)
        if item and current is not None:
            current["items"].append({"name": item.group(1), "url": item.group(2), "why": item.group(3)})
    return [s for s in out if s["items"]]


def public(items: list[dict]) -> list[dict]:
    """Drop private keys (starting with _) before writing data for the site."""
    return [{k: v for k, v in item.items() if not k.startswith("_")} for item in items]
