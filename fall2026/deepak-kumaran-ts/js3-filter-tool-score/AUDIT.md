# AUDIT.md: the reject audit of filter v1

Job-Search Agent 3. Facts in sections 1 to 6 were written by Claude Code (claude-opus-5-5) on 2026-11-25 from committed files only; each number cites its file. Sections 7 to 9 are Deepak's.

## 1. What was audited

- Filter: v1 (FILTER.md as committed in 494cfdd, with the clarifications in 9c3a903 and 685d231), run on every posting of `data/postings-20261125T200226Z.jsonl` (1285 postings from the live run `runs/20261125T200226Z`). Output: `data/filter-v1.jsonl`: keep 3, reject 1282, abstain 0, plus one board-level abstention for `greenhouse:stripe-js2-nonexistent` (commit e9573dc).
- Sheet: `audit/audit-v1.csv`, drawn with audit seed 7375031 (commit 8be6822), near-decision group appended (commit de07a0e, FILTER.md section 2 as amended in ce97f9a). The 40 held-out postings were excluded; their keys were recomputed from the held-out seeds and `labels/heldout.csv` was not opened.
- Verdicts: Deepak's, given with `python -m jobwatch label audit/audit-v1.csv` and committed by Deepak in ad58e97 (45 of 45 rows).
- Facts: `python -m jobwatch audit-stats` wrote `audit/audit-v1-stats.json` and `audit/audit-v1-facts.md`; `scripts/clopper_pearson_check.py 15 30` wrote `audit/audit-v1-ci-check.txt` (commit 9a055be).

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
| random_reject | 30 | 15/30 | 15/30 | 15/30 (misses) | 0/30 |
| near_decision | 12 | 6/12 | 6/12 | 6/12 (misses) | 0/12 |

Source: `audit/audit-v1-facts.md`, table. The 21 errors, by the first reason in the filter's output: no role word 10, exclusion term 8, known nonmatching location 2, E01 1 (`audit/audit-v1-stats.json`, `groups.*.errors`). Each error is listed with its title, location, filter reasons and verdict in `audit/audit-v1-facts.md`, "Filter errors".

The close_call_keep and near_decision groups are the whole of their pools, not samples, so no sampling interval applies to them: 0 of the 3 kept postings and 6 of the 12 role-matched rejects were judged against the filter.

## 3. The random rejects: miss rate and its exact interval

- Misses: 15 of 30 random rejects were judged relevant. Rate 15/30 = 0.5000.
- Exact (Clopper-Pearson) 95% interval: [0.3130, 0.6870] (`jobwatch/stats.py`, bisection on exact binomial sums; `audit/audit-v1-facts.md`).
- Independent recomputation: lower 0.312970, upper 0.687030 (`scripts/clopper_pearson_check.py`, beta quantiles from a continued-fraction incomplete beta function, no shared code; `audit/audit-v1-ci-check.txt`). The two agree to 4 decimals; `tests/js3/test_js3_stats.py` checks them against each other for 8 (k, n) pairs and against the closed forms for k = 0 and k = n.
- Sample size: n = 30, drawn from a frame of 1242 rejects (all v1 rejects outside the held-out set). The run has 1282 rejects; the 40 held-out postings, all rejected by v1, are outside the frame.
- As a count: the interval times the frame is 388.7 to 853.3, so between about 389 and 853 of the 1242 rejects in the frame would be judged relevant by the same verdicts, at 95% confidence, if the 30 are representative of the frame (`audit/audit-v1-facts.md`).

## 4. OVERRIDEs

None. No row of `audit/audit-v1.csv` has an override_reason (`audit/audit-v1-stats.json`, `overrides`).

## 5. Relevant verdicts where a mechanical reading of FILTER.md section 0 differs

FILTER.md section 0 says every verdict follows the labeling rule and a departure is marked OVERRIDE. 24 verdicts are relevant (3 + 15 + 6). For 18 of them, with no OVERRIDE, the title has a word from the section 0 seniority list (intern, staff, principal, director, lead, head, manager) or the location is not Boston, New York/NYC, Seattle or US-qualified Remote as the filter reads it:

- title word manager: 4 (all random_reject); lead: 1 (random_reject); intern: 3 (near_decision)
- location not a target market: 9 (7 random_reject, 2 near_decision); bare Remote: 1 (random_reject)
- total 4 + 1 + 3 + 9 + 1 = 18; no row has both a title word and a location difference

Each row is listed in `audit/audit-v1-facts.md`, "Verdicts of relevant without an OVERRIDE where a mechanical reading of FILTER.md section 0 differs". This is a check of the rule's words only: section 0 also says the text takes priority over the title, and job family is not checked mechanically. The verdicts are Deepak's and were not changed.

## 6. False-friend candidates

Every positive match (a role, location or topic rule) in an audited posting judged not_relevant: 28 matches in 8 postings (`audit/audit-v1-stats.json`, `false_friend_candidates`; each with its span, quote and sentence in `audit/audit-v1-facts.md`). By rule: T01 Python 6, T06 Machine Learning 6, T12 Inference 4, R05 Data Scientist 3, R01 Machine Learning Engineer 2, T08 LLM 2, L02 New York 1, T07 Deep Learning 1, T11 Model Evaluation 1, T05 scikit-learn 1, R03 AI Engineer 1.

Sentences in which a candidate matched, quoted from the facts file:
- T12 "inference": "Applying probability distributions, statistical inference, and hypothesis testing to quantify uncertainty and evaluate business outcomes" (greenhouse:stripe:8194285); "... machine learning, statistical modeling, causal inference, optimization, experimentation, and all forms of analytics." (greenhouse:stripe:5601879 and 8043052).
- R03 "AI Engineer" in the title "Forward Deployed AI Engineer" (lever:palantir:ff1029bd-bb6d-4d78-a03e-5f9744d0b798).
- T01 "Python" in "Python, R, Matlab, SQL) is a plus." (lever:palantir:79c3f906-622b-4261-8fc6-8af0028caa27).

All 8 postings were rejected by v1 for other reasons, so none of these matches changed a decision in this sample.

## 7. What this sample can honestly show

TODO(Deepak)

## 8. The named false friend

TODO(Deepak)

## 9. Rule decisions after this audit

TODO(Deepak): for each proposed change, say what it is; Claude Code then measures it on the audit rows only and adds a FILTER.md changelog row with every cell filled except Decision.
