from pathlib import Path

import pytest

from agent_memory import store as store_mod


def test_append_and_load(tmp_path):
    p = tmp_path / "memory.jsonl"
    r = store_mod.append(p, "fixed login bug", tags=["Bug", " auth "], session="s1")
    assert r["text"] == "fixed login bug"
    assert r["tags"] == ["auth", "bug"]
    assert r["session"] == "s1"
    assert len(r["id"]) == 8
    assert store_mod.load_all(p) == [r]


def test_append_empty_raises(tmp_path):
    with pytest.raises(ValueError):
        store_mod.append(tmp_path / "m.jsonl", "   ")


def test_load_missing_file_is_empty(tmp_path):
    assert store_mod.load_all(tmp_path / "nope.jsonl") == []


def test_delete_by_prefix(tmp_path):
    p = tmp_path / "m.jsonl"
    r1 = store_mod.append(p, "one")
    store_mod.append(p, "two")
    assert store_mod.delete(p, r1["id"][:4]) is True
    assert [r["text"] for r in store_mod.load_all(p)] == ["two"]
    assert store_mod.delete(p, "deadbeef") is False
