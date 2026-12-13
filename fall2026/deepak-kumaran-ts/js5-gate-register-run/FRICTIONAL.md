# FRICTIONAL.md: Job-Search Agent 5

Deepak Kumaran T S · INFO 7375 · fall 2026

Entries are collected at each phase with AskUserQuestion, with the real time, and written verbatim from my answers. Where I picked an option Claude Code drafted, the entry says so.

## Entries

### Phase 0: setup and the JS4 import (2026-12-13, answers given at 15:15 ET)
Context, written by Claude Code from the record:
- Starter files: commit 4988f95.
- JS4 import of code, tests and the files its tests read: commit 8d93248 (201 files, cmp identical, 797 passed; see evidence/import/js4_import_0c.txt).
- Day-1 dataset and day-2 run import: commit 52c5396 (38 files; see evidence/import/js4_import_0d.txt).
- Fact-check fixes: commit 918d079.
- The Phase 0 decisions (same six boards; Madison not used; failure = a posting closed after approval) were chosen from options drafted by Claude Code.
- These four questions were asked three times. The first two rounds came back as bare topic hints, which the own-words rule does not accept.

- Tried or expected: "I expected the Phase 0 setup and JS4 import to complete smoothly, with the existing tests providing a clear indication that the project was ready for the next phase." (my words)
- Unexpected: "I realized that completing the setup was only one part of the process, and I still needed to understand the grading requirements, controlled failure selection, and decisions involved in moving forward." (my words)
- Accepted, changed or rejected from Claude: "Claude Code provided options for recording my Phase 0 experience, and I needed to distinguish between documenting an actual observation and including a statement that did not reflect something I personally experienced." (my words)
- Understand now: "I now understand that Frictional is intended to document my own reasoning, expectations, decisions, and learning throughout the project rather than simply summarize what the AI completed." (my words)

### Phase 1: APPROVAL, REGISTER and the failure prediction (2026-12-13, answers given at 15:43 ET)
Context, written by Claude Code from the record:
- Phase 1 evidence: commit 3f76a22.
- The documents were committed before any gate code: commit be66970.
- Every decision was chosen from options drafted by Claude Code.
- Each section's sentence is in my words.
- Three of my sentences were asked again because they conflicted with an earlier decision, a rule or a committed fact:
  - the expiry wording;
  - "never contacted without my explicit approval" against the Never rule;
  - the consent sentence against evidence/phase1/raw_email_count.txt.
- The prediction was confirmed with a status line saying its trigger evidence is not yet captured.

- Tried or expected: "I expected to define clear approval rules, data-handling restrictions, and safety boundaries before building the agent, and I wanted the controlled-failure prediction to test whether the system could detect a job posting that became unavailable after my initial approval." (my words)
- Unexpected: "I did not expect the policy pages to lack clear data labels, the search to find only two role mailboxes instead of recruiter email addresses, or the clearance-related posting to contain no role keyword; I also realized that three of my earlier statements needed to be asked again because they contained conflicting information." (my words)
- Accepted, changed or rejected from Claude: "I accepted Claude Code's proposed approval, registration, and safety boundaries, but I clarified the statements that contained conflicting information and kept the rule that sensitive authorization-related language must be escalated to a human rather than automatically accepted or rejected by the agent." (my words)
- Understand now: "I now understand that building a reliable job-search agent is not just about finding matching job postings; it also requires clear human approval, careful handling of personal information, up-to-date evidence, and strict safety rules so that the agent never makes unauthorized decisions on my behalf." (my words)
