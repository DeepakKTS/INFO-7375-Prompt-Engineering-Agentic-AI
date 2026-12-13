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

### Phase 2: building the gate (2026-12-13, answers given at 15:58 ET)
Context, written by Claude Code from the record:
- The gate interface spec, GATE_API.md, came before any gate code (530b4f2).
- My test: I described it in words, and Claude Code wrote the code, committed red (1774de8) before jobwatch/gate.py. I first chose to save it myself, then changed my mind.
- The gate and its tests: 52dbb42.
- The visa false positive: red 81e0860, green afe6335.
- The commands: 240b79c.
- The mutation check, rerun in 3db53e8: all 9 wrong versions caught. My test is among those that catch "old approval accepted after one posting changes" (evidence/mutants/mutation_check.txt).
- Claude Code wrote all the code, the other tests and the scripts.

- Tried or expected: "I expected to describe the behavior I wanted to test in plain language, then have Claude Code translate that description into a test before implementing the gate; I wanted the test to define the expected safety behavior rather than simply confirm that the code worked." (my words)
- Unexpected: "I did not expect the test to catch one of the nine incorrect versions, particularly the case where an old approval was accepted after a job posting changed. I also found it useful to see the visa fix test committed in a failing state first (81e0860) and then passing after the correction (afe6335). The email scan finding zero addresses in the derived files was another unexpected but reassuring result." (my words)
- Accepted, changed or rejected from Claude: "I accepted Claude Code's implementation of the gate, additional tests, and supporting scripts, but I did not rely on the generated code alone. I checked the behavior against my requirements, paid particular attention to stale approvals and visa-related validation, and kept the failing-to-passing test evidence as proof that the fixes addressed the issues. I accepted the implementation only after the relevant checks passed." (my words)
- Understand now: "I now understand that reliable automation requires more than writing code: tests must define the expected safety behavior first, approvals must become invalid when the underlying information changes, and every fix must be verified through repeatable checks rather than simply trusting that the implementation works." (my words)
