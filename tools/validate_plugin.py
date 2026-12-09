#!/usr/bin/env python3
"""Validate the plugin structure: manifests, skill and agent frontmatter."""
import json
import pathlib
import re
import sys

try:
    import yaml
except ImportError:
    sys.exit("pip install pyyaml")

root = pathlib.Path(__file__).resolve().parents[1]
plugins = sorted(p for p in (root / "plugins").iterdir() if (p / ".claude-plugin" / "plugin.json").exists())
errors = []

market = json.loads((root / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
listed = {e["name"]: e for e in market.get("plugins", [])}
for plugin in plugins:
    meta = json.loads((plugin / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    entry = listed.get(meta["name"])
    if not entry:
        errors.append(f"{plugin.name}: not listed in marketplace.json")
    elif entry.get("version") != meta.get("version"):
        errors.append(f"{plugin.name}: version {meta.get('version')} != marketplace {entry.get('version')}")

for mf in [root / ".claude-plugin" / "marketplace.json"] + [p / ".claude-plugin" / "plugin.json" for p in plugins]:
    try:
        data = json.loads(mf.read_text(encoding="utf-8"))
        if not re.fullmatch(r"[a-z0-9-]+", data.get("name", "")):
            errors.append(f"{mf}: name must be kebab-case")
        texts = [data.get("description", ""), (data.get("metadata") or {}).get("description", "")]
        texts += [e.get("description", "") for e in data.get("plugins", [])]
        for text in texts:
            if len(text) > 500:
                errors.append(f"{mf}: a description is {len(text)} characters; the limit is 500")
    except Exception as e:
        errors.append(f"{mf}: {e}")


def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError("missing frontmatter")
    return yaml.safe_load(text.split("---\n", 2)[1])


for skill in sorted(s for p in plugins for s in (p / "skills").iterdir()):
    f = skill / "SKILL.md"
    try:
        fm = frontmatter(f)
        if fm.get("name") != skill.name:
            errors.append(f"{f}: name '{fm.get('name')}' != folder '{skill.name}'")
        d = fm.get("description", "")
        if not d or len(d) > 1024:
            errors.append(f"{f}: description missing or over 1024 characters ({len(d)})")
    except Exception as e:
        errors.append(f"{f}: {e}")

for agent in sorted(a for p in plugins for a in (p / "agents").glob("*.md")):
    try:
        fm = frontmatter(agent)
        for k in ("name", "description", "model", "color"):
            if k not in fm:
                errors.append(f"{agent}: missing {k}")
        if fm.get("model") not in ("inherit", "haiku", "sonnet", "opus"):
            errors.append(f"{agent}: invalid model {fm.get('model')}")
    except Exception as e:
        errors.append(f"{agent}: {e}")

for y in list(root.rglob("*.yaml")):
    try:
        yaml.safe_load(y.read_text(encoding="utf-8"))
    except Exception as e:
        errors.append(f"{y}: {e}")

print("\n".join(errors) if errors else "plugin OK")
sys.exit(1 if errors else 0)
