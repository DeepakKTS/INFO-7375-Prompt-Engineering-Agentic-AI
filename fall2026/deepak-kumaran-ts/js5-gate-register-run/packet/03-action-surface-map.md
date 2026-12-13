# 03 Action-surface map

Part of the Chapter 15 packet (Job-Search Agent 5, Deepak Kumaran T S). Written by Claude Code (claude-opus-5-5), 2026-12-13, from committed files. Every link carries the phrase it relies on, and scripts/link_check.py opened each target and found the phrase (result in [LINKS.md](LINKS.md) "every link in the packet, opened and checked").

| Surface | What it can do | Who triggers it | Guard |
|---|---|---|---|
| `python -m jobwatch loop` | GET six board lists | me | allow-list, budgets, PAUSE file ([REGISTER.md](../REGISTER.md#owners) "Pause = a committed file") |
| `dataset`, `filter` | read raw bodies, write data/ | me | read and write dirs in jobwatch/policy.py |
| `propose` | write proposals/<id>.json and its fingerprint | me | attention budget 5 ([APPROVAL.md](../APPROVAL.md#6-attention-budget) "5 items per review") |
| `lookup`, `gate --fresh` | one GET per item to its own endpoint | me | allow-list; no retries; PAUSE |
| `approve`, `revoke` | append to approvals/approvals.json (compare-and-swap) | Claude Code, only from my AskUserQuestion answer | approver name in config/approvers.json; this is not authentication |
| `evaluate` | GET per evaluation item; write evaluation/ | me | as lookup |
| apply, email, message, log in | **nothing: no code path exists** | nobody | [REGISTER.md](../REGISTER.md#never) "The agent may never" |

The JS2 loop's exits and budgets are unchanged except for the PAUSE check: [JS2 GATE.md](https://github.com/DeepakKTS/INFO-7375-Prompt-Engineering-Agentic-AI/blob/b2ac5333102cafb5d72cf5f297715d326801dcf5/fall2026/deepak-kumaran-ts/js2-loop-tools-diff/GATE.md#1-exits) "1. Exits".
