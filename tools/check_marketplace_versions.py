#!/usr/bin/env python3
"""Check that marketplace.json lists the current version of every plugin.

Local entries are compared with their plugin.json; GitHub entries with the
plugin.json on the main branch of their repository. Without network the GitHub
entries are skipped unless --strict is given. --warn-only reports differences
and exits 0 (CI on push: the repositories are published one after another).
"""
import argparse
import json
import pathlib
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]


def remote_manifest(repo):
    url = f"https://raw.githubusercontent.com/{repo}/main/.claude-plugin/plugin.json"
    with urllib.request.urlopen(url, timeout=20) as r:
        return json.loads(r.read().decode("utf-8")), url


def main():
    p = argparse.ArgumentParser()
    g = p.add_mutually_exclusive_group()
    g.add_argument("--strict", action="store_true")
    g.add_argument("--warn-only", action="store_true")
    a = p.parse_args()
    market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
    errors, checked = [], 0
    for entry in market.get("plugins", []):
        src, listed = entry.get("source"), entry.get("version")
        try:
            if isinstance(src, str):
                path = ROOT / src / ".claude-plugin" / "plugin.json"
                actual, where = json.loads(path.read_text(encoding="utf-8")), str(path.relative_to(ROOT))
            elif isinstance(src, dict) and src.get("source") == "github":
                actual, where = remote_manifest(src["repo"])
            else:
                continue
        except Exception as e:
            (errors.append if a.strict else lambda m: print("skipped: " + m))(f"{entry.get('name')}: {e}")
            continue
        checked += 1
        if listed and listed != actual.get("version"):
            errors.append(f"{entry['name']}: marketplace lists {listed}, {where} has {actual.get('version')}")
        if actual.get("name") != entry.get("name"):
            errors.append(f"{entry['name']}: {where} is named {actual.get('name')!r}")
    if errors and a.warn_only:
        print("\n".join("warning: " + e for e in errors))
        return 0
    print("\n".join(errors) if errors else f"marketplace versions OK ({checked} plugins)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
