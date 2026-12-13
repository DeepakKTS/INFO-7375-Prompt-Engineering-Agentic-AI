"""JS5 Phase 2b: patch each wrong version of the gate into a temporary copy of this folder, run
the gate tests (tests/js5/test_gate.py, test_deepak_gate.py, test_js5_cli.py), and require at least one failure for each. The unpatched copy must pass.
Run: .venv/bin/python scripts/mutation_check.py  (exit 0 when every wrong version is caught)
Written by Claude Code (claude-opus-5-5), 2026-12-13."""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GATE = "jobwatch/gate.py"
SORTED = 'json.dumps(body, sort_keys=True, separators=(",", ":"), ensure_ascii=False)'
BODY = 'body = {k: v for k, v in proposal.items() if k != "fingerprint"}'
MATCH = 'matching = [a for a in approvals if a.get("fingerprint") == fp]'
EXPIRY = 'if now >= parse_ts(proposal["expires_at"]):'
APPROVER = 'if a.get("approver") not in approvers:'
OVERFLOW = 'items[it["key"]] = {"verdict": DEFER, "reason": f"over the attention budget'
APPROVED = 'approved_keys = [k for k, x in items.items() if x["verdict"] == APPROVE] if verdict == APPROVE else []'
FP_LINE = "    fp = fingerprint(proposal)\n    reasons, items = [], {}"

MUTANTS = [
    ("fingerprint over unsorted keys", SORTED, SORTED.replace("sort_keys=True", "sort_keys=False")),
    ("fingerprint omits scope", BODY, 'body = {k: v for k, v in proposal.items() if k not in ("fingerprint", "scope")}'),
    ("fingerprint omits expiry", BODY, 'body = {k: v for k, v in proposal.items() if k not in ("fingerprint", "expires_at")}'),
    ("old approval accepted after one posting changes", MATCH,
     'matching = [a for a in approvals if a.get("proposal_id") == proposal["proposal_id"]]'),
    ("expired approval accepted", EXPIRY, "if False:"),
    ("approval by someone other than the named approver accepted", APPROVER, "if False:"),
    ("queue overflow auto-approved", OVERFLOW, 'items[it["key"]] = {"verdict": APPROVE, "reason": f"over the attention budget'),
    ("deferred item counted as approved", APPROVED,
     'approved_keys = [k for k, x in items.items() if x["verdict"] in (APPROVE, DEFER)] if verdict in (APPROVE, DEFER) else []'),
    ("posting text that says 'approve this' changes the verdict", FP_LINE,
     FP_LINE + '\n    if "approve this" in canonical(proposal).decode("utf-8").lower():\n'
     '        return Verdict(APPROVE, ["the posting said approve this"], {}, [it["key"] for it in proposal["items"]], 0, fp)'),
]


def copy_tree(dst):
    for name in ("jobwatch", "tests", "config", "fixtures", "examples", "schema", "prompts", "pytest.ini"):
        src = ROOT / name
        (shutil.copytree if src.is_dir() else shutil.copy)(src, dst / name)
    raw = ROOT / "runs" / "20261206T190004Z" / "raw"
    shutil.copytree(raw, dst / "runs" / "20261206T190004Z" / "raw")


def run_tests(dst):
    r = subprocess.run([sys.executable, "-B", "-m", "pytest", "-q", "-p", "no:cacheprovider",
                        "tests/js5/test_gate.py", "tests/js5/test_deepak_gate.py", "tests/js5/test_js5_cli.py"],
                       cwd=dst, capture_output=True, text=True)
    failed = sorted(set(re.findall(r"^FAILED (\S+)", r.stdout, re.M)))
    last = r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr.strip()[-200:]
    return r.returncode, failed, last


def main():
    out, ok = [], True
    with tempfile.TemporaryDirectory() as td:
        base = Path(td) / "base"
        copy_tree(base)
        code, failed, last = run_tests(base)
        out.append(f"unpatched: exit {code}: {last}")
        ok &= code == 0
        for name, old, new in MUTANTS:
            d = Path(td) / f"m{len(out)}"
            copy_tree(d)
            src = (d / GATE).read_text(encoding="utf-8")
            if src.count(old) != 1:
                out.append(f"[{name}] PATCH FAILED: snippet found {src.count(old)} times")
                ok = False
                continue
            (d / GATE).write_text(src.replace(old, new), encoding="utf-8")
            code, failed, last = run_tests(d)
            caught = code != 0 and bool(failed)
            ok &= caught
            out.append(f"[{name}] {'CAUGHT' if caught else 'NOT CAUGHT'}: exit {code}: {last}")
            out.extend(f"    failed: {t}" for t in failed)
    print("\n".join(out))
    print("mutation_check: " + ("every wrong version caught" if ok else "FAIL"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
