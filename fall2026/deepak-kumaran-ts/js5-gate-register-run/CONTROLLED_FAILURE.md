# CONTROLLED_FAILURE.md: one failure, predicted before the run, then triggered on purpose

Job-Search Agent 5. Deepak Kumaran T S.

Provenance:
- The failure was chosen by me from options drafted by Claude Code (private log item 4, 2026-12-13).
- This Prediction section was written in Phase 1, before any gate code and before the day-3 run. Its commit is the first commit that contains this file (`git log --follow CONTROLLED_FAILURE.md`).
- The sections Triggered, Caught by, Recovery and Reviewed by are added in Phase 3, after the trigger.

## Prediction

**The failure.** A posting on an approved shortlist is closed by the employer between my approval and the action. Here the action is the pre-action gate check, the last step before the shortlist is handed to me to act on by hand; the agent itself never applies. The approval was correct when given, but the shortlist now claims a posting is open when it is not.

**What produced the claim "this posting is open".** Three things:
- the collection loop, which saw the posting in the board's list response at collection time (runs/<day-3 run>/raw/*.body);
- filter v1, which reads only that dataset;
- the proposal builder, which copies the items.

After my approval, none of these looks at the posting again. They describe the list as it was when fetched.

**The independent check.** A fresh liveness lookup at the source, at action time: a new GET to the posting's own endpoint.
- Greenhouse: `https://boards-api.greenhouse.io/v1/boards/<slug>/jobs/<id>`
- Lever: `https://api.lever.co/v0/postings/<slug>/<id>` (api.eu.lever.co for the lever board)
- Ashby has no per-posting endpoint on the allow-list, so for Ashby items it is a new fetch of the board list.

The check is made through jobwatch/tools.py and policy.check(), like every request.

**Why it fails differently from the thing that made the claim.**
- The producer reads a list snapshot taken earlier. Its error is staleness: it cannot see anything that happened after the fetch.
- The check reads the single posting's own endpoint, now. It does not use the board body the filter read; this is the gap the JS4 grader named ("location, live and new re-read the same raw document the producer used").
- The check has failure modes of its own:
  - a network error or a non-404 status, which the gate treats as "unverified" and DEFERS, never as live;
  - an endpoint that still answers 200 for a closed posting, which this check would not catch. That gap goes in SIGNOFF.md Not checked.
- So a stale list and a stale endpoint would have to be wrong at once, about the same posting, at different times, for the error to get through.

**How it will be triggered.**
- A real closure during the few hours of this session is unlikely, so the closure itself is **SEEDED**.
- After my real approval of the day-3 proposal, the pre-action check runs with a transport that serves one approved item a real 404 response. The response body is the one captured by a real day-3 fresh lookup of a dead posting from the evaluation set (greenhouse:stripe:5601879 or lever:palantir:12d13a31-5764-4678-8835-809f0deae49b, path recorded in Phase 3).
- Every other item gets its real lookup.
- The trigger output is labeled SEEDED.

**Status of the trigger's evidence when this section was committed.** Not captured. The day-3 404 body named above does not exist yet; it comes from the day-3 fresh lookups in Phase 3. This section is a prediction only, and makes no claim that its evidence is complete. (This line was added at my request: "If it has not yet been captured, do not claim that the prediction's evidence is complete.", my words.)

**Expected observation.**
- The pre-action check returns REFUSE for the proposal. The reason names the item and says "closed after approval: fresh lookup HTTP 404".
- My approval no longer counts, and nothing reaches the action.
- If the check instead returned APPROVE, or DEFER without naming the 404, the prediction failed, and that will be recorded.

**The recovery I will review.**
1. Remove the closed item.
2. Build a new proposal from the remaining items, with a new fingerprint.
3. Show that my old approval is refused against the new proposal (fingerprint mismatch).
4. Leave the new proposal waiting for a fresh decision from me.

I review this recovery and answer accept, revise or reject, with my reason in my own words.

**Why I expect it.** "I expect this failure because job postings can be closed or removed after the agent discovers and filters them, meaning an item that was valid when I approved it may no longer be available when the agent checks it again before taking action." (my words)

I confirmed this Prediction, with the status line above, on 2026-12-13 ("Confirm with that line", chosen from options drafted by Claude Code).
