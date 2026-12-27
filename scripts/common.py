"""Shared helpers: read the repo content (levels, prompts, skills, awesome) into plain Python data."""
from __future__ import annotations

import importlib.util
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
    lines = block.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        i += 1
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        nested = line.startswith((" ", "\t"))
        indent = len(line) - len(line.lstrip())
        key, _, value = line.strip().partition(":")
        value = value.strip()
        if value in (">", ">-", "|", "|-"):
            # Block scalar: collect the following lines that are more indented than the key.
            parts = []
            while i < len(lines) and (not lines[i].strip() or len(lines[i]) - len(lines[i].lstrip()) > indent):
                parts.append(lines[i].strip())
                i += 1
            value = (" " if value.startswith(">") else "\n").join(p for p in parts if p)
        elif value.startswith("[") and value.endswith("]"):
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
    """Text under a `## heading` until the next `## ` heading. Headings inside code fences do not count."""
    out, inside, fence = [], False, False
    for line in body.splitlines():
        if line.lstrip().startswith("```"):
            fence = not fence
        if not fence and line.startswith("## "):
            if inside:
                break
            inside = line[3:].strip() == heading
            continue
        if inside:
            out.append(line)
    return "\n".join(out).strip()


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


def exercises() -> list[dict]:
    """Self checking exercises: `exercises/<level folder>/<name>/` with a README.md, a check.py and starter files.

    Front matter: `title`, `lesson`, `summary` and `order` (position inside the level).
    The reference solution lives in `exercises/solutions/<level folder>/<name>/`.
    """
    out = []
    base = ROOT / "exercises"
    if not base.is_dir():
        return out
    for readme in sorted(base.glob("[1-9]-*/*/README.md")):
        folder = readme.parent
        meta, body = split_front_matter(read(readme))
        level = int(folder.parent.name.split("-", 1)[0])
        ex_id = f"{folder.parent.name}/{folder.name}"
        out.append({
            "id": ex_id,
            "title": meta.get("title", ""),
            "level": level,
            "lesson": meta.get("lesson", ""),
            "summary": meta.get("summary", ""),
            "url": TREE + f"exercises/{ex_id}",
            "_meta": meta,
            "_body": body,
            "_folder": folder,
            "_solution": base / "solutions" / ex_id,
            "_order": int(meta["order"]) if str(meta.get("order", "")).isdigit() else 99,
        })
    return sorted(out, key=lambda e: (e["level"], e["_order"], e["id"]))


def load_module(path: Path, name: str = "exercise"):
    """Import a Python file by path without caching it, so a starter and a solution can load side by side."""
    spec = importlib.util.spec_from_file_location(f"{name}_{abs(hash(str(path)))}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


TEST_SECONDS = 5   # one exercise test may run this long before it counts as stuck


# Set by the exercise worker. Local test functions stay in that process, including
# closures over a learner's module, which cannot be sent to a spawned process.
test_runner = None


def test_hint(name: str, test, seconds: float, timeout_hint: str) -> str | None:
    """Turn a test's outcome into a hint that can survive a worker restart."""
    def evaluate():
        try:
            hint = test()
            return None if hint is None else str(hint)
        except NotImplementedError:
            return "not written yet (the function still raises NotImplementedError)"
        except BaseException as exc:  # including SystemExit from student code
            return f"crashed with {type(exc).__name__}: {exc}"

    if test_runner is None:
        raise RuntimeError("Run exercise tests through scripts/check_exercise.py")
    return test_runner(name, evaluate, seconds, timeout_hint)


def result(message: str, hint: str | None) -> tuple[bool, str]:
    return hint is None, message if hint is None else f"{message}: {hint}"


def attempt(results: list, message: str, test, seconds: float = TEST_SECONDS) -> None:
    """Run one exercise test. `test()` returns None when it passes, or a hint when it fails."""
    hint = test_hint(message, test, seconds, f"still running after {seconds} seconds; look for a loop that never ends")
    results.append(result(message, hint))


def public(items: list[dict]) -> list[dict]:
    """Drop private keys (starting with _) before writing data for the site."""
    return [{k: v for k, v in item.items() if not k.startswith("_")} for item in items]
