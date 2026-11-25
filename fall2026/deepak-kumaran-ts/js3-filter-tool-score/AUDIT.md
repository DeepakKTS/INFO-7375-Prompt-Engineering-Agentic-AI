# AUDIT.md: the reject audit of filter v1

Job-Search Agent 3. Facts in sections 1 to 6 were written by Claude Code (claude-opus-5-5) on 2026-11-25 from committed files only; each number cites its file. Sections 7 to 9 are Deepak's.

## 1. What was audited

- Filter: v1 (FILTER.md as committed in 494cfdd, with the clarifications in 9c3a903 and 685d231), run on every posting of `data/postings-20261125T200226Z.jsonl` (1285 postings from the live run `runs/20261125T200226Z`). Output: `data/filter-v1.jsonl`: keep 3, reject 1282, abstain 0, plus one board-level abstention for `greenhouse:stripe-js2-nonexistent` (commit e9573dc).
- Sheet: `audit/audit-v1.csv`, drawn with audit seed 7375031 (commit 8be6822), near-decision group appended (commit de07a0e, FILTER.md section 2 as amended in ce97f9a). The 40 held-out postings were excluded; their keys were recomputed from the held-out seeds and `labels/heldout.csv` was not opened.
- Verdicts, first pass: Deepak's, committed in ad58e97 (45 of 45 rows). They were cleared after the section 0 consistency check (section 5 below, first run, commit 9a055be) found mis-keys: Deepak reported he had likely used r as "reject". The labeler then gained a hint on every row ("r = RELEVANT to Riley (worth her time), n = NOT relevant. r does not mean reject.") and a `--clear` option (commit aadf062).
- Verdicts, second pass (used everywhere below): Deepak cleared and relabeled all 45 rows with `python -m jobwatch label`, committed in 2c9665e. Compared with the first pass, 5 of 45 rows changed, all random_reject: 3 relevant to not_relevant (greenhouse:stripe:7554002, greenhouse:stripe:8330801, ashby:notion:10437426-14c8-4c45-8075-67959ce80393) and 2 not_relevant to relevant (lever:palantir:1a581b97-ce5b-4b4c-84b0-dd54cf8cfe14, greenhouse:stripe:8283778) (`git diff ad58e97 2c9665e -- audit/audit-v1.csv`).
- Facts: `python -m jobwatch audit-stats` wrote `audit/audit-v1-stats.json` and `audit/audit-v1-facts.md`; `scripts/clopper_pearson_check.py 14 30` wrote `audit/audit-v1-ci-check.txt` (commit 0ffa01e). The first-pass versions of these files are in commit 9a055be.

| Group (FILTER.md section 2) | Asked | Drawn | Pool | Note |
|---|---|---|---|---|
| close_call_reject | 10 | 0 | 0 | v1 has no scored rejects (shortfall 10) |
| close_call_keep | 5 | 3 | 3 | every kept posting (shortfall 2) |
| random_reject | 30 | 30 | 1242 | random.Random(7375031).sample |
| random_keep | 10 | 0 | 0 | all 3 keeps already drawn above (shortfall 10) |
| near_decision | all | 12 | 12 | every role-matched v1 reject outside the held-out set; no sampling |

Source: the comment lines of `audit/audit-v1.csv`.

## 2. The filter's errors against Deepak's verdicts

An error is a kept posting judged not_relevant, or a rejected posting judged relevant (`jobwatch/auditstats.py`).

| Group | Audited | Judged relevant | Judged not_relevant | Filter errors | OVERRIDEs |
|---|---|---|---|---|---|
| close_call_keep | 3 | 3/3 | 0/3 | 0/3 | 0/3 |
| random_reject | 30 | 14/30 | 16/30 | 14/30 (misses) | 0/30 |
| near_decision | 12 | 6/12 | 6/12 | 6/12 (misses) | 0/12 |

Source: `audit/audit-v1-facts.md`, table. The 20 errors, by the first reason in the filter's output: exclusion term 9, no role word 8, known nonmatching location 2, E01 1 (`audit/audit-v1-stats.json`, `groups.*.errors`). Each error is listed with its title, location, filter reasons and verdict in `audit/audit-v1-facts.md`, "Filter errors".

The close_call_keep and near_decision groups are the whole of their pools, not samples, so no sampling interval applies to them: 0 of the 3 kept postings and 6 of the 12 role-matched rejects were judged against the filter.

## 3. The random rejects: miss rate and its exact interval

- Misses: 14 of 30 random rejects were judged relevant. Rate 14/30 = 0.4667.
- Exact (Clopper-Pearson) 95% interval: [0.2834, 0.6567] (`jobwatch/stats.py`, bisection on exact binomial sums; `audit/audit-v1-facts.md`).
- Independent recomputation: lower 0.283418, upper 0.656745 (`scripts/clopper_pearson_check.py`, beta quantiles from a continued-fraction incomplete beta function, no shared code; `audit/audit-v1-ci-check.txt`). The two agree to 4 decimals; `tests/js3/test_js3_stats.py` checks them against each other for 8 (k, n) pairs and against the closed forms for k = 0 and k = n.
- Sample size: n = 30, drawn from a frame of 1242 rejects (all v1 rejects outside the held-out set). The run has 1282 rejects; the 40 held-out postings, all rejected by v1, are outside the frame.
- As a count: the interval times the frame is 352.0 to 815.7, so between about 352 and 816 of the 1242 rejects in the frame would be judged relevant by the same verdicts, at 95% confidence, if the 30 are representative of the frame (`audit/audit-v1-facts.md`).
- First pass, for the record: 15/30, interval [0.3130, 0.6870] (commit 9a055be).

## 4. OVERRIDEs

None. No row of `audit/audit-v1.csv` has an override_reason (`audit/audit-v1-stats.json`, `overrides`).

## 5. Relevant verdicts where a mechanical reading of FILTER.md section 0 differs

FILTER.md section 0 says every verdict follows the labeling rule and a departure is marked OVERRIDE. 23 verdicts are relevant (3 + 14 + 6). For 16 of them (11 random_reject, 5 near_decision), with no OVERRIDE, the title has a word from the section 0 seniority list (intern, staff, principal, director, lead, head, manager) or the location is not Boston, New York/NYC, Seattle or US-qualified Remote as the filter reads it:

- title word: manager 5, intern 3, lead 1
- location not a target market 7, bare Remote 1
- one row has both (greenhouse:stripe:8283778 "Program Manager, Brand Studio", Canada); 9 + 8 - 1 = 16

Each row is listed in `audit/audit-v1-facts.md`, "Verdicts of relevant without an OVERRIDE where a mechanical reading of FILTER.md section 0 differs". This is a check of the rule's words only: section 0 also says the text takes priority over the title, and job family is not checked mechanically. The verdicts are Deepak's and were not changed. On the first pass the same check listed 18 of 24 (commit 9a055be).

## 6. False-friend candidates

Every positive match (a role, location or topic rule) in an audited posting judged not_relevant: 30 matches in 8 postings (`audit/audit-v1-stats.json`, `false_friend_candidates`; each with its span, quote and sentence in `audit/audit-v1-facts.md`). By rule: T01 Python 7, T06 Machine Learning 6, T12 Inference 4, T08 LLM 3, R05 Data Scientist 3, R01 Machine Learning Engineer 2, T14 RAG 1, T07 Deep Learning 1, T11 Model Evaluation 1, T05 scikit-learn 1, R03 AI Engineer 1.

Sentences in which a candidate matched, quoted from the facts file:
- T12 "inference": "Applying probability distributions, statistical inference, and hypothesis testing to quantify uncertainty and evaluate business outcomes" (greenhouse:stripe:8194285); "... machine learning, statistical modeling, causal inference, optimization, experimentation, and all forms of analytics." (greenhouse:stripe:5601879 and 8043052).
- T08 "LLM" and T14 "RAG" in one sentence of "Forward Deployed Engineer, GTM, AMER": "Experience designing or implementing AI-powered workflows, including work with MCPs, APIs, LLM applications, prompt engineering, retrieval/RAG systems or workflow orchestration." (ashby:notion:10437426-14c8-4c45-8075-67959ce80393).
- R03 "AI Engineer" in the title "Forward Deployed AI Engineer" (lever:palantir:ff1029bd-bb6d-4d78-a03e-5f9744d0b798).
- T01 "Python" in "Python, R, Matlab, SQL) is a plus." (lever:palantir:79c3f906-622b-4261-8fc6-8af0028caa27).

All 8 postings were rejected by v1 for other reasons, so none of these matches changed a decision in this sample.

## 7. What this sample can honestly show

TODO(Deepak)

## 8. The named false friend

TODO(Deepak)

## 9. Rule decisions after this audit

TODO(Deepak): for each proposed change, say what it is; Claude Code then measures it on the audit rows only and adds a FILTER.md changelog row with every cell filled except Decision.
