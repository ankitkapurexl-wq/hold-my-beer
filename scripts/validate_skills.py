#!/usr/bin/env python3
"""Validate every skill in skills/ against the Agent Skills format and this pack's rules.

Standard library only. Exit code 0 when valid, 1 when any error is found.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
RESERVED = ("anthropic", "claude")
MAX_DESC = 1024
MAX_LINES = 500
DESC_BUDGET = 6000  # total description characters across the pack
LINK_RE = re.compile(r"`((?:references|assets|scripts)/[^`\s]+)`")


def parse_frontmatter(text):
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---", 4)
    if end == -1:
        return None, text
    raw, body = text[4:end], text[end + 4:]
    fm = {}
    for line in raw.splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        if ":" not in line:
            raise ValueError(f"cannot parse frontmatter line: {line!r}")
        k, v = line.split(":", 1)
        v = v.strip()
        if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
            v = v[1:-1]
        fm[k.strip()] = v
    return fm, body


def main():
    errors, warnings, total_desc = [], [], 0
    dirs = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    if not dirs:
        errors.append("no skills found")
    for d in dirs:
        f = d / "SKILL.md"
        tag = d.name
        if not f.exists():
            errors.append(f"{tag}: missing SKILL.md")
            continue
        text = f.read_text(encoding="utf-8")
        try:
            fm, body = parse_frontmatter(text)
        except ValueError as e:
            errors.append(f"{tag}: {e}")
            continue
        if fm is None:
            errors.append(f"{tag}: SKILL.md must start with YAML frontmatter")
            continue
        name, desc = fm.get("name", ""), fm.get("description", "")
        if name != d.name:
            errors.append(f"{tag}: name '{name}' must match folder name")
        if not NAME_RE.match(name) or len(name) > 64:
            errors.append(f"{tag}: name must be lowercase letters, numbers and hyphens, up to 64 characters")
        if any(r in name for r in RESERVED):
            errors.append(f"{tag}: name must not contain reserved words {RESERVED}")
        if not desc:
            errors.append(f"{tag}: description is required")
        elif len(desc) > MAX_DESC:
            errors.append(f"{tag}: description is {len(desc)} characters (max {MAX_DESC})")
        elif "use when" not in desc.lower() and "use at" not in desc.lower() and "use before" not in desc.lower() and "use for" not in desc.lower() and "use after" not in desc.lower():
            warnings.append(f"{tag}: description should say when to use the skill ('Use when ...')")
        if re.match(r"^(I|You|We)\b", desc):
            warnings.append(f"{tag}: description should be written in the third person")
        if "license" not in fm:
            warnings.append(f"{tag}: no license field")
        total_desc += len(desc)
        lines = body.count("\n") + 1
        if lines > MAX_LINES:
            errors.append(f"{tag}: body has {lines} lines (max {MAX_LINES})")
        if "done when" not in body.lower():
            warnings.append(f"{tag}: no 'Done when' checklist")
        for ref in set(LINK_RE.findall(body)):
            if not (d / ref).exists():
                errors.append(f"{tag}: referenced file '{ref}' does not exist")
        for p in d.rglob("*"):
            if p.is_file() and p.suffix == ".py":
                src = p.read_text(encoding="utf-8")
                for bad in ("import requests", "urllib.request", "http.client", "subprocess", "socket", "pip install"):
                    if bad in src:
                        errors.append(f"{tag}: script {p.relative_to(d)} uses '{bad}' (scripts must be offline and standard-library)")
    if total_desc > DESC_BUDGET:
        errors.append(f"total description length {total_desc} exceeds budget {DESC_BUDGET}")

    for mf in (ROOT / ".claude-plugin" / "plugin.json", ROOT / ".claude-plugin" / "marketplace.json"):
        try:
            data = json.loads(mf.read_text(encoding="utf-8"))
        except Exception as e:
            errors.append(f"{mf.name}: {e}")
            continue
        if mf.name == "plugin.json" and data.get("name") != "hold-my-beer":
            errors.append("plugin.json: name must be 'hold-my-beer'")
        if mf.name == "marketplace.json":
            for k in ("name", "owner", "plugins"):
                if k not in data:
                    errors.append(f"marketplace.json: missing '{k}'")

    trig = ROOT / "evals" / "triggers.json"
    if trig.exists():
        t = json.loads(trig.read_text(encoding="utf-8"))
        for d in dirs:
            entry = t.get(d.name)
            if not entry:
                warnings.append(f"{d.name}: no trigger prompts in evals/triggers.json")
            elif len(entry.get("should", [])) < 10 or len(entry.get("should_not", [])) < 10:
                warnings.append(f"{d.name}: fewer than 10 should / should_not trigger prompts")

    for w in warnings:
        print(f"warning: {w}")
    for e in errors:
        print(f"error: {e}")
    print(f"\n{len(dirs)} skills checked, {len(errors)} errors, {len(warnings)} warnings, {total_desc} description characters in total.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
