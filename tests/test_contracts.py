import re

from conftest import ROOT

FORGE = ROOT / "plugins" / "story-forge"


def test_catalog_ids_are_unique_and_cited_ids_exist():
    text = (FORGE / "reference" / "check-catalog.md").read_text(encoding="utf-8")
    ids = re.findall(r"^\| (Q-\d{2}) \|", text, flags=re.M)
    assert len(ids) == len(set(ids))
    cited = set()
    for f in FORGE.rglob("*.md"):
        cited |= set(re.findall(r"Q-\d{2}", f.read_text(encoding="utf-8")))
    assert cited <= set(ids), sorted(cited - set(ids))
