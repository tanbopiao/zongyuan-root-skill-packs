import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from zongyuan_skill_packs.core import build


def test_pack_ready():
    r = build([{"name": "a", "version": "1.0"}])
    assert r["ready"] and len(r["pack"]) == 1


def test_incomplete_manifest_excluded():
    r = build([{"name": "a"}, {"name": "b", "version": "1.0"}])
    assert not r["ready"] and len(r["excluded"]) == 1
