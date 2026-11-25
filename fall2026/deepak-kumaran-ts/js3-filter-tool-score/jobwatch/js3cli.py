"""JS3 subcommands of `python -m jobwatch` (one entry point; cli.main dispatches here).

Each command builds its own Policy naming exactly the folders it may read and write, and does
every disk access through jobwatch/tools.py.

    dataset --run runs/<run-id>        reads runs/; writes data/
    heldout --dataset <jsonl> --seed-a N --seed-b M
                                       reads data/, labels/; writes labels/heldout.csv, data/texts/
    label <csv>                        reads labels/, audit/, shortlist/, data/; writes the csv's folder
    filter --dataset <jsonl> --version v1
                                       reads data/; writes data/filter-<version>.jsonl
"""
import argparse
import os
import sys

from jobwatch.policy import Policy
from jobwatch.tools import Tools

JS3_COMMANDS = ("dataset", "heldout", "label", "filter")
LABEL_FOLDERS = ("labels", "audit", "shortlist")


def tools_for(read_dirs, write_dirs=(), root=None, **kw):
    return Tools(Policy(root or os.getcwd(), read_dirs=read_dirs, write_dirs=write_dirs), **kw)


def build_parser():
    parser = argparse.ArgumentParser(prog="python -m jobwatch", description="JS3 commands")
    sub = parser.add_subparsers(dest="command", required=True)
    d = sub.add_parser("dataset", help="build data/postings-<run-id>.jsonl from a committed run")
    d.add_argument("--run", required=True, help="runs/<run-id>")
    h = sub.add_parser("heldout", help="draw the sealed held-out set (FILTER.md section 7), once")
    h.add_argument("--dataset", required=True)
    h.add_argument("--seed-a", type=int, required=True)
    h.add_argument("--seed-b", type=int, required=True)
    lb = sub.add_parser("label", help="label a sheet by hand, one row at a time (Deepak runs this)")
    lb.add_argument("csv")
    f = sub.add_parser("filter", help="run a filter version on every posting of a dataset (FILTER.md sections 1-4)")
    f.add_argument("--dataset", required=True)
    f.add_argument("--version", default="v1")
    return parser


def cmd_dataset(args):
    from jobwatch import dataset

    tools = tools_for(read_dirs=("runs",), write_dirs=("data",))
    lines, meta = dataset.build(tools, args.run)
    path = dataset.write(tools, lines, meta)
    flagged = sum(s["boilerplate"] for ln in lines for s in ln["sentences"])
    total = sum(len(ln["sentences"]) for ln in lines)
    print(f"dataset: {path}: {meta['postings']} postings from run {meta['run_id']} "
          f"(failed boards: {', '.join(meta['failed_boards']) or 'none'}); "
          f"{flagged} of {total} body sentences flagged boilerplate")
    return 0


def _run_id_of(dataset_path):
    name = os.path.basename(dataset_path)
    if not (name.startswith("postings-") and name.endswith(".jsonl")):
        raise ValueError("dataset must be data/postings-<run-id>.jsonl")
    return name[len("postings-"):-len(".jsonl")]


def cmd_heldout(args):
    from jobwatch import heldout

    tools = tools_for(read_dirs=("data", "labels"), write_dirs=("labels/heldout.csv", "data/texts"))
    sizes, rows = heldout.run(tools, args.dataset, {"A": args.seed_a, "B": args.seed_b}, _run_id_of(args.dataset))
    print(f"heldout: {heldout.SHEET}: {len(rows)} rows; stratum A pool {sizes['A']} (seed {args.seed_a}), "
          f"stratum B pool {sizes['B']} (seed {args.seed_b})")
    return 0


def cmd_label(args):
    from jobwatch import label

    folder = os.path.dirname(os.path.normpath(args.csv))
    if folder not in LABEL_FOLDERS:
        raise ValueError(f"label: the sheet must be directly in one of {', '.join(LABEL_FOLDERS)}")
    tools = tools_for(read_dirs=("labels", "audit", "shortlist", "data"), write_dirs=(folder,), allow_rewrite=True)
    return label.run(tools, args.csv)


def _load_dataset(tools, dataset_path):
    import json

    from jobwatch import dataset

    meta = json.loads(tools.read_file(dataset_path[:-len(".jsonl")] + ".meta.json").decode("utf-8"))
    return dataset.load(tools, dataset_path), meta


def cmd_filter(args):
    import json

    from jobwatch import filter as flt

    _run_id_of(args.dataset)
    tools = tools_for(read_dirs=("data",), write_dirs=(f"data/filter-{args.version}.jsonl",))
    lines, meta = _load_dataset(tools, args.dataset)
    outs = flt.run(lines, meta, flt.VERSIONS[args.version])
    body = "".join(json.dumps(o, ensure_ascii=False, sort_keys=True) + "\n" for o in outs)
    tools.write_file(f"data/filter-{args.version}.jsonl", body.encode("utf-8"))
    counts = {}
    for o in outs:
        counts[o["decision"]] = counts.get(o["decision"], 0) + 1
    posts = [o for o in outs if o.get("scope") != "board"]
    print(f"filter {args.version}: data/filter-{args.version}.jsonl: {len(posts)} postings: "
          f"keep {sum(o['decision'] == 'keep' for o in posts)}, reject {sum(o['decision'] == 'reject' for o in posts)}, "
          f"abstain {sum(o['decision'] == 'abstain' for o in posts)}; failed boards (abstain, once each): "
          f"{len(outs) - len(posts)}")
    return 0


def main(argv):
    try:
        args = build_parser().parse_args(argv)
    except SystemExit as e:
        return e.code if isinstance(e.code, int) else 2
    try:
        return {"dataset": cmd_dataset, "heldout": cmd_heldout, "label": cmd_label, "filter": cmd_filter}[args.command](args)
    except Exception as e:
        print(f"jobwatch: {args.command}: {type(e).__name__}: {e}", file=sys.stderr)
        return 1
