# FRICTIONAL.md: Job-Search Agent 4

Deepak Kumaran T S · INFO 7375 · fall 2026

Entries are collected at each phase with AskUserQuestion, with the real time, and written verbatim from my answers. Where I picked an option Claude Code drafted, the entry says so. Entries written later are marked (retrospective).

## Entries

### Phase 0: setup and facts (2026-12-06 12:55 EST, entry written the same session)
Commits: e8ccb47 (starter files), e339ff6 (JS3 import, 738 passed), 9e9085d (day-1 dataset), f261a72 (CAPTURE.md and evidence/manual-capture/20261206T174236Z), d127b51 (fact-check fix). Collected by AskUserQuestion; all four answers below are options I picked, so each is marked "chosen from options drafted by Claude Code". My first answers to questions 1 and 4 were not answers (pasted guidance text), so Claude Code asked those two again.

- **What I tried or expected:** "I expected the JS3 import to be a straight copy with 738 passing, and the 'gone' ids to come back 404 on the first try." (chosen from options drafted by Claude Code)
- **What happened that I did not expect:** "Both ids Claude Code guessed were gone (oldest postings) returned 200. Only ids missing between the 11-10 and 11-25 lists returned 404." (chosen from options drafted by Claude Code; see CAPTURE.md, requests 02, 04, 06, 07)
- **What I accepted, changed or rejected from Claude:** "I accepted the import and capture as run, and chose 2 more GETs for known-gone ids when the guessed ones were live. I kept field_survey.py despite the 'no .py' rule, with disclosure." (chosen from options drafted by Claude Code)
- **What I understand now or still do not:** "An old posting is not a gone posting; only a fresh lookup at the source says gone, and even a 404 needs the board checked first." (chosen from options drafted by Claude Code)
