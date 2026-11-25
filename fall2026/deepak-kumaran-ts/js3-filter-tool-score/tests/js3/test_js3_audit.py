"""Phase 3b: the reject-audit draw. Written by Claude Code (claude-opus-5-5), 2026-11-25.
All filter outputs here are SEEDED (hand-built)."""
import js3kit  # noqa: F401
from jobwatch import audit


def out(i, decision, score, board="seeded:b"):
    return {"key": f"{board}:{i}", "board": board, "posting_id": str(i), "decision": decision, "score": score}


def outputs():
    o = [out(i, "reject", None) for i in range(100)]                 # gate rejects
    o += [out(100 + i, "reject", 7) for i in range(14)]               # scored rejects, all at 7
    o += [out(200 + i, "keep", 8 + (i % 3)) for i in range(12)]       # kept: 8, 9, 10
    o += [out(300 + i, "abstain", None) for i in range(5)]
    o.append({"key": None, "board": "seeded:failed", "posting_id": None, "scope": "board", "decision": "abstain", "score": None})
    return o


def test_groups_are_disjoint_exclude_heldout_and_abstentions_and_follow_the_order():
    hk = {"seeded:b:100", "seeded:b:200", "seeded:b:5"}
    g, pools = audit.draw(outputs(), hk, seed=1)
    keys = [o["key"] for grp in g.values() for o in grp]
    assert len(keys) == len(set(keys)) and not set(keys) & hk
    assert all(o["decision"] != "abstain" for grp in g.values() for o in grp)
    assert [len(g[k]) for k in audit.SIZES] == [10, 5, 30, 6]
    assert all(o["score"] == 7 for o in g["close_call_reject"])
    assert pools == {"close_call_reject": 13, "close_call_keep": 11, "random_reject": 102, "random_keep": 6}


def test_close_call_keeps_take_the_nearest_scores_first():
    g, _ = audit.draw(outputs(), set(), seed=1)
    assert sorted(o["score"] for o in g["close_call_keep"]) == [8, 8, 8, 8, 9]


def test_draw_is_reproducible_with_the_seed_and_varies_with_it():
    a, _ = audit.draw(outputs(), set(), seed=4)
    b, _ = audit.draw(list(reversed(outputs())), set(), seed=4)
    c, _ = audit.draw(outputs(), set(), seed=5)
    keys = lambda g: [o["key"] for grp in g.values() for o in grp]  # noqa: E731
    assert keys(a) == keys(b) and keys(a) != keys(c)


def test_shortfall_when_there_are_no_scored_rejects():
    o = [out(i, "reject", None) for i in range(40)] + [out(100 + i, "keep", 13) for i in range(3)]
    g, pools = audit.draw(o, set(), seed=1)
    assert [len(g[k]) for k in audit.SIZES] == [0, 3, 30, 0]
    assert pools["close_call_reject"] == 0 and pools["random_keep"] == 0
