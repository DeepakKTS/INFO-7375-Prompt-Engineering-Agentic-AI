"""PLAN.md section 2: the acyclicity check and the separate executability check.

Usage (from the js4-plan-evidence-memory folder):
    python3 scripts/plan_check.py PLAN.md

Reads the fenced block that starts with ```json plan-graph. Prints the topological order (or the
cycle), then checks each step in that order:
  (a) inputs: every edge into the step comes from a step earlier in the order, every step but the
      first has at least one incoming edge, and the step's reads are covered by read_dirs;
  (b) permissions: writes covered by write_dirs, hosts covered by hosts_allowed;
  (c) budget: the running worst-case request count stays within max_requests, where the fetch
      step's worst case is boards_in_config * (1 + max_retries_per_action);
  (d) boards: boards_in_config <= max_boards.
Exit 0 when acyclic and executable, 1 otherwise. Stdlib only.
"""
import json
import re
import sys

BLOCK = re.compile(r"```json plan-graph\n(.*?)\n```", re.S)


def load(path):
    m = BLOCK.search(open(path, encoding="utf-8").read())
    if not m:
        raise SystemExit(f"{path}: no ```json plan-graph block")
    return json.loads(m.group(1))


def topo(steps, edges):
    """Kahn's algorithm. Returns (order, cycle_nodes); ties broken by step order in the file."""
    names = list(steps)
    indeg = {s: 0 for s in names}
    out = {s: [] for s in names}
    for e in edges:
        out[e["from"]].append(e["to"])
        indeg[e["to"]] += 1
    ready = [s for s in names if indeg[s] == 0]
    order = []
    while ready:
        s = ready.pop(0)
        order.append(s)
        for t in out[s]:
            indeg[t] -= 1
            if indeg[t] == 0:
                ready.append(t)
        ready.sort(key=names.index)
    return order, [s for s in names if indeg[s] > 0]


def covered(path, allowed):
    parts = path.split("/")
    return any(parts[: len(a.split("/"))] == a.split("/") for a in allowed)


def main(path):
    g = load(path)
    steps, edges, perm, bud = g["steps"], g["edges"], g["permissions"], g["budgets"]
    problems = []
    for e in edges:
        for end in ("from", "to"):
            if e[end] not in steps:
                problems.append(f"edge {e['from']}->{e['to']}: unknown step {e[end]}")
        if not e.get("cond", "").strip():
            problems.append(f"edge {e['from']}->{e['to']}: no condition")
    if problems:
        print("\n".join(problems))
        return 1
    order, cyc = topo(steps, edges)
    if cyc:
        print(f"CYCLE: steps never become ready: {', '.join(cyc)}")
        return 1
    print(f"acyclic: topological order {' -> '.join(order)}")

    pos = {s: i for i, s in enumerate(order)}
    incoming = {s: [e for e in edges if e["to"] == s] for s in steps}
    worst_fetch = bud["boards_in_config"] * (1 + bud["max_retries_per_action"])
    used = 0
    for s in order:
        st = steps[s]
        notes = []
        if pos[s] > 0 and not incoming[s]:
            notes.append("no incoming edge (runs with no hand-off)")
        for e in incoming[s]:
            if pos[e["from"]] >= pos[s]:
                notes.append(f"input from {e['from']} is not earlier")
        notes += [f"read {r} not in read_dirs" for r in st["reads"] if not covered(r, perm["read_dirs"])]
        notes += [f"write {w} not in write_dirs" for w in st["writes"] if not covered(w, perm["write_dirs"])]
        notes += [f"host {h} not allowed" for h in st["hosts"] if h not in perm["hosts_allowed"]]
        req = st["requests_max"]
        if st["hosts"] and "api.ashbyhq.com" in st["hosts"] and req < worst_fetch:
            notes.append(f"requests_max {req} below the fetch worst case {worst_fetch}")
        used += req
        if used > bud["max_requests"]:
            notes.append(f"worst-case requests {used} > max_requests {bud['max_requests']}")
        status = "ok" if not notes else "NOT RUNNABLE: " + "; ".join(notes)
        print(f"{s}: inputs {len(incoming[s])} edge(s), requests {req} (running {used}/{bud['max_requests']}): {status}")
        problems += [f"{s}: {n}" for n in notes]
    if bud["boards_in_config"] > bud["max_boards"]:
        problems.append(f"boards_in_config {bud['boards_in_config']} > max_boards {bud['max_boards']}")
    if problems:
        print(f"executable: NO ({len(problems)} problem(s))")
        return 1
    print(f"executable: yes (worst-case requests {used} <= {bud['max_requests']})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "PLAN.md"))
