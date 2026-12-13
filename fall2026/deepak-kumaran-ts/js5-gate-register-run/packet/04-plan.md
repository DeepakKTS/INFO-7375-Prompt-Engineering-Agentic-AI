# 04 Plan

Part of the Chapter 15 packet (Job-Search Agent 5, Deepak Kumaran T S). Written by Claude Code (claude-opus-5-5), 2026-12-13, from committed files. Every link carries the phrase it relies on, and scripts/link_check.py opened each target and found the phrase (result in [LINKS.md](LINKS.md) "every link in the packet, opened and checked").

**The base plan.** The search run's plan is JS4's, reviewed twice and imported unchanged: [PLAN.md](../PLAN.md#1-steps) "1. Steps". Its stop conditions and refusal paths still hold: [PLAN.md](../PLAN.md#4-stop-conditions-and-refusal-paths) "4. Stop conditions and refusal paths".

**What JS5 added after the plan's step S10.** The new steps, in the order they ran on 2026-12-13 (commits in [REPORT.md](../REPORT.md) "the supervised run of 2026-12-13"):
1. collect: `loop`, exit 3 (INCOMPLETE because of the deliberate 404 board);
2. `dataset`, then `filter --version v1`;
3. `propose`: 3 items, fingerprint;
4. `lookup`: fresh GETs at each item's own endpoint;
5. my decision at the gate, recorded with `approve`;
6. `gate`, the pre-action check: approval predicate plus fresh lookups.

The documents came before the gate code: APPROVAL.md, REGISTER.md and the failure prediction are in commit be66970, and the first gate code is in a later commit (52dbb42).
