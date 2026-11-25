# FILTER.md: what reaches me, and why (v1)

Job-Search Agent 3, "The Filter, the Tool, and the Score". Deepak Kumaran T S, INFO 7375, fall 2026.

TODO(Deepak): this is a skeleton. Fill sections 0, 1 and 2 yourself, edit the drafted sections 3 to 7, then delete this line and commit before any filter code exists.

Provenance: sections 3 to 7 were drafted in a claude.ai chat (Claude Opus 5.5, 2026-11-25). Sections 0 to 2 (the relevance rules, their reasons, the weights and the threshold) are mine. My edits to the drafted sections: TODO(Deepak).

Started from: my JS2 agent (personal repo commit b2ac533), which carries the JS1 RECORD rule. Lectern and the Reallocation Engine were not used. TODO(Deepak): change this line if that is no longer true.

| Version | Date | What changed | Commit |
|---|---|---|---|
| v1 | TODO(Deepak) | first version, written before the build | (filled when committed) |

## 0. Who this filter is for, and how I label

- Persona: Riley Okafor, the fictional résumé from JS1 (examples/persona_resume.json). Target role in one sentence: TODO(Deepak).
- Labeling rule: TODO(Deepak). One short paragraph saying when a posting is "relevant" (worth Riley's time) and when it is not. Every hand verdict I give follows this rule. A verdict that departs from it is marked OVERRIDE with a reason, and the reasons are reported. (In JS1, about half my labels contradicted my own rule. This line exists so that does not happen again.)

## 1. Relevance rules (v1)

Matching (drafted, edit if you disagree): case-insensitive, whole-word token matching after the JS1 normalization (two html.unescape passes, tags stripped, whitespace collapsed). Multi-word phrases match as consecutive tokens. Body matches ignore boilerplate (section 3).

TODO(Deepak): one row per rule. Phase 0 lists the JS1 RECORD rule's word lists so you can keep, change or drop each one; a kept row says "inherited (JS1)".

| ID | Kind (exclude, role, topic, location, text) | Words or pattern | Matched in (title, location, body) | Weight | Origin (inherited, hand-set, fitted) | Reason (one line) |
|---|---|---|---|---|---|---|
| R01 | | | | | | |

## 2. Score, threshold and close calls

TODO(Deepak): fill every value and its origin.
- Score: an excluded posting is rejected whatever else matches. Otherwise score = the sum of the weights of the matched rules. Each topic rule counts once per posting, however often it matches.
- Threshold T = TODO. A posting is kept when score >= T. Origin: TODO.
- Location: TODO (a gate that rejects, or a weighted rule).
- Ties: score descending, then board, then posting id ascending.
- Close calls: the 10 rejected and the 5 kept postings whose scores are nearest T. These numbers are hand-set.

## 3. Evidence rules (drafted, edit)

The posting's own text is its title, location and description fields as fetched in a committed run, after the section 1 normalization. Nothing else counts as evidence: not the company's website, not my knowledge of the company, not another posting.

A claim is one short statement in a shortlist justification, with the field it is about and an exact quote from the posting text, located by character offsets.

- **Supported:** the quote exists in the posting text, it is not boilerplate, and read in its sentence it states the claim.
- **Contradicted:** a quote in the posting text states something incompatible with the claim (for example, the claim says remote and the text says on-site in one city).
- **Insufficient:** no quote can be found, the only quote is boilerplate, or the quote is about something else.

**Boilerplate:** a sentence that appears verbatim in at least 50% of one board's postings in the same collection run. Boilerplate can never support a claim about the role. The 50% is hand-set.

**Who labels:** a checker pre-labels each claim (quote found or not, boilerplate or not). My hand label is final, and every disagreement with the pre-label is reported.

## 4. Abstention: when the agent must say "I cannot tell" (drafted, edit)

For a posting, the agent answers "I cannot tell: <reason>" instead of keep or reject when:
1. the description field is missing or empty, or the board failed in that run;
2. the decision depends on a field that is missing (for example, the score crosses T only through the location rule and the location is empty);
3. a claim that the keep decision needs is labeled insufficient.

An abstention is reported as an abstention, never as a reject.

## 5. Expected sources (filled after Gate 0)

TODO(Deepak): fill from Gate 0 and the capture. For each board: the system, the host, the fields the agent reads (named as they appear in the captured bodies, not from memory), and the answer when a field is missing.

## 6. Wrong versions the tests must catch (drafted, edit)

| ID | Wrong version | What it gets wrong |
|---|---|---|
| F01 | Substring matching instead of whole words | "ml" inside "html", "ai" inside "maintain" or "retail" |
| F02 | Topic words counted inside boilerplate | every posting at a company whose About text says "AI" scores the same |
| F03 | A topic word counted every time it appears | long postings rank first |
| F04 | A missing location treated as a match | postings with no location pass the location rule |
| F05 | Insufficient treated as supported | the abstention rule never fires |
| F06 | Ties broken by fetch order | the shortlist changes between identical runs |

## 7. Labels: the held-out set (drafted design, edit)

- Drawn once, with a recorded seed, from one committed collection run, before any filter code exists. It is disjoint from every audit sample.
- Pool: TODO(Deepak). A pure random sample of all postings would hold very few relevant ones, so a precision or recall measured on it would rest on one or two postings. The draft design draws N = 40 at random from postings whose title contains at least one word from a broad list (TODO: your list), and states plainly that the measurements say nothing about postings outside that pool.
- Labeled by me, blind: I see title, location and text, never the filter's score.
- Committed (sealed) before any rule, weight, threshold or prompt is chosen. Used only for the Phase 6 measurements.

## 8. Changelog: rules added, cut or rejected after measuring

| Version | Date | Change | Measured on | Before → after | Decision (added, cut, rejected) | Commit |
|---|---|---|---|---|---|---|
