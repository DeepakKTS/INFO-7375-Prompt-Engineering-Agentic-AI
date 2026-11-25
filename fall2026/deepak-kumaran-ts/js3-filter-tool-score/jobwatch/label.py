"""The labeling helper: python -m jobwatch label <csv>. Deepak runs it; Claude Code never does.

One row at a time, starting at the first row whose answer column is empty (so it resumes):
  - posting sheets (labels/heldout.csv: column "label"; audit sheets: column "verdict"):
    shows the posting's text file (title, location, URL, normalized text), paged, and asks
        r = relevant, n = not_relevant, o = OVERRIDE (asks r or n, then the reason)
    and writes the answer column and override_reason (empty unless o).
  - claims sheets (columns "claim" and "note"): shows the claim, its field and quote, then the
    posting text, paged, and asks s = supported, c = contradicted, i = insufficient, then an
    optional note; writes "label" and "note".
It saves the sheet after every answer and changes no other column. It never shows a score, a
decision, a matched rule, an audit group, a stratum or a pre-label: it prints only the posting
key, the claim columns named above and the text file. All disk access is through tools.
"""
import textwrap

from jobwatch import sheets

PAGE_LINES = 30
WIDTH = 100
POSTING_ANSWERS = {"r": "relevant", "n": "not_relevant"}
CLAIM_ANSWERS = {"s": "supported", "c": "contradicted", "i": "insufficient"}


def sheet_kind(columns):
    cols = set(columns)
    if {"claim", "label", "note"} <= cols:
        return "claims", "label", "note"
    if {"verdict", "override_reason"} <= cols:
        return "posting", "verdict", "override_reason"
    if {"label", "override_reason"} <= cols:
        return "posting", "label", "override_reason"
    raise ValueError("not a labeling sheet: need label+override_reason, verdict+override_reason, or claim+label+note")


def pages(text):
    lines = []
    for para in text.split("\n"):
        lines.extend(textwrap.wrap(para, WIDTH) or [""])
    return [lines[i:i + PAGE_LINES] for i in range(0, len(lines), PAGE_LINES)] or [[]]


def _ask_choice(ask, prompt, choices):
    while True:
        a = ask(prompt).strip().lower()
        if a in choices:
            return a


def _show_and_ask(text, ask, out, prompt_choices, header):
    ps = pages(text)
    for i, page in enumerate(ps, 1):
        out("\n".join(page))
        if i < len(ps):
            a = ask(f"--- page {i}/{len(ps)} of {header}: Enter = next page, or answer {'/'.join(prompt_choices)}, q = quit: ").strip().lower()
            if a in prompt_choices or a == "q":
                return a
    return _ask_choice(ask, f"--- end of {header}: answer {'/'.join(prompt_choices)}, q = quit: ",
                       set(prompt_choices) | {"q"})


def run(tools, path, ask=input, out=print):
    comments, columns, rows = sheets.read_sheet(tools, path)
    kind, answer_col, reason_col = sheet_kind(columns)
    todo = [i for i, r in enumerate(rows) if not (r.get(answer_col) or "").strip()]
    out(f"{path}: {len(rows) - len(todo)} of {len(rows)} rows answered; {len(todo)} to go.")
    done = 0
    for i in todo:
        row = rows[i]
        body = tools.read_file(row["text_path"]).decode("utf-8")
        header = f"row {i + 1} of {len(rows)} ({row.get('posting_key', '')})"
        out(f"\n===== {header} =====")
        if kind == "claims":
            out(f"Claim: {row['claim']}\nField: {row.get('field', '')}\nQuote: {row.get('quote', '')}\n")
            a = _show_and_ask(body, ask, out, list(CLAIM_ANSWERS), header)
            if a == "q":
                break
            row[answer_col] = CLAIM_ANSWERS[a]
            row[reason_col] = ask("Optional note (Enter for none): ").strip()
        else:
            a = _show_and_ask(body, ask, out, ["r", "n", "o"], header)
            if a == "q":
                break
            if a == "o":
                direction = _ask_choice(ask, "OVERRIDE: your verdict, r = relevant or n = not_relevant: ", {"r", "n"})
                reason = ""
                while not reason:
                    reason = ask("OVERRIDE reason (required): ").strip()
                row[answer_col], row[reason_col] = POSTING_ANSWERS[direction], reason
            else:
                row[answer_col], row[reason_col] = POSTING_ANSWERS[a], ""
        sheets.write_sheet(tools, path, comments, columns, rows)
        done += 1
    left = sum(1 for r in rows if not (r.get(answer_col) or "").strip())
    out(f"\nSaved {path}: {done} answered this session; {left} left.")
    return 0
