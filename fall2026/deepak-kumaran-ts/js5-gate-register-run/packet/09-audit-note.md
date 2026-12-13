# 09 Audit note

Part of the Chapter 15 packet (Job-Search Agent 5, Deepak Kumaran T S).

## 1. Predictions, written before the review

Recorded 2026-12-13 through AskUserQuestion and committed before the reviewer ran.

**What I predicted the reviewer would raise** (chosen from options drafted by Claude Code):
- "Approver is just a name": config/approvers.json holds a name string, and nothing authenticates who answered.
- "The failure was SEEDED": the closure was simulated with a real 404 body.
- "Small or soft eval set": 10 real items, both authorization items are also rejected by the filter, and the keyword-only item was skipped only because it had closed.

I did not predict "Claude wrote most of it", which was offered as an option.

**In my words:** "I expect the reviewer to identify the issues I documented, but may miss problems that only become visible through independent testing rather than reviewing the written evidence." (my words)

## 2. The review

(added after the review: reviewer, model ID and date, prompt and raw response in evidence/audit-review/)

## 3. Findings and my judgments

(added after the review)

## 4. Gap Account

(added after the review, in my words)
