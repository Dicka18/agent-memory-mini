from agent_memory import search as search_mod


def _rec(text, tags=None):
    return {"id": "x", "timestamp": "2026-11-29T00:00:00+00:00",
            "session": "default", "text": text, "tags": tags or []}


def test_recall_ranks_best_match_first():
    recs = [_rec("login bug fixed"), _rec("login page style"), _rec("database migration")]
    out = search_mod.recall(recs, "login bug")
    assert [r["text"] for r in out] == ["login bug fixed", "login page style"]


def test_recall_matches_tags():
    recs = [_rec("something else", tags=["auth"])]
    assert search_mod.recall(recs, "auth") == recs


def test_recall_no_match_is_empty():
    assert search_mod.recall([_rec("hello")], "zzz") == []


def test_recall_empty_query_is_newest_first():
    recs = [_rec("first"), _rec("second")]
    assert [r["text"] for r in search_mod.recall(recs, "", limit=2)] == ["second", "first"]


def test_recall_sort_recency_newest_first_ignoring_score():
    recs = [_rec("login bug fixed"), _rec("login page style")]
    out = search_mod.recall(recs, "login bug", sort="recency")
    assert [r["text"] for r in out] == ["login page style", "login bug fixed"]


def test_recall_sort_score_is_default():
    recs = [_rec("login bug fixed"), _rec("login page style")]
    out = search_mod.recall(recs, "login bug", sort="score")
    assert [r["text"] for r in out] == ["login bug fixed", "login page style"]
    assert [r["text"] for r in search_mod.recall(recs, "login bug")] == [
        "login bug fixed", "login page style",
    ]
