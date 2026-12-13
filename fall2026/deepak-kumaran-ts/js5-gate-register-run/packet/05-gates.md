# 05 Gates

Part of the Chapter 15 packet (Job-Search Agent 5, Deepak Kumaran T S). Written by Claude Code (claude-opus-5-5), 2026-12-13, from committed files. Every link carries the phrase it relies on, and scripts/link_check.py opened each target and found the phrase (result in [LINKS.md](LINKS.md) "every link in the packet, opened and checked").

**The approval gate.** [APPROVAL.md](../APPROVAL.md#2-the-approval-predicate) "What must be true for an approval to count" defines it:
- a yes binds the proposal's fingerprint, scope and expiry;
- only I may give it;
- it stops counting on any change, expiry, a newer run, a failed fresh lookup, or a revocation.

**Verdicts.** REFUSE, DEFER and ESCALATE are defined in [APPROVAL.md](../APPROVAL.md#4-refuse-defer-escalate) "this needs someone else".

**What cleared it on day 3.**
- I recorded APPROVE for the day-3 proposal ([approval record](../approvals/approvals.json) "Deepak Kumaran T S").
- The gate then returned APPROVE ([gate output](../proposals/20261213T205808Z-v1/gate-after-approval-check.json) "approved by Deepak Kumaran T S").

**What the gate refused.**
- A SEEDED copy with one title changed: "fingerprint mismatch" ([demo](../evidence/phase3/fingerprint_demo.txt) "fingerprints differ: True").
- The same proposal after a SEEDED closure: [trigger](../evidence/phase3/controlled_failure_trigger.txt) "closed after approval: fresh lookup HTTP 404".

**Proof the gate's tests bite.** Nine wrong versions were patched in, and each was caught: [mutation check](../evidence/mutants/mutation_check.txt) "every wrong version caught".

**Earlier gates reused.**
- JS2's loop gate (exits, budgets, repeat rule): [JS2 GATE.md](https://github.com/DeepakKTS/INFO-7375-Prompt-Engineering-Agentic-AI/blob/b2ac5333102cafb5d72cf5f297715d326801dcf5/fall2026/deepak-kumaran-ts/js2-loop-tools-diff/GATE.md#3-repeat-rule) "3. Repeat rule".
- JS3's abstention gate: [JS3 FILTER.md](https://github.com/DeepakKTS/INFO-7375-Prompt-Engineering-Agentic-AI/blob/25da6f53e6295ffaf540582528ce0749dd5f94f6/fall2026/deepak-kumaran-ts/js3-filter-tool-score/FILTER.md) "Abstention: when the agent must say".
