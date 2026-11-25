"""JS3 subcommands of `python -m jobwatch` (one entry point; cli.main dispatches here).

Each command builds its own Policy naming exactly the folders it may read and write, and does
every disk access through jobwatch/tools.py.

    dataset --run runs/<run-id>        reads runs/; writes data/
"""
import argparse
import os
import sys

from jobwatch.policy import Policy
from jobwatch.tools import Tools

JS3_COMMANDS = ("dataset",)


def tools_for(read_dirs, write_dirs=(), root=None, **kw):
    return Tools(Policy(root or os.getcwd(), read_dirs=read_dirs, write_dirs=write_dirs), **kw)


def build_parser():
    parser = argparse.ArgumentParser(prog="python -m jobwatch", description="JS3 commands")
    sub = parser.add_subparsers(dest="command", required=True)
    d = sub.add_parser("dataset", help="build data/postings-<run-id>.jsonl from a committed run")
    d.add_argument("--run", required=True, help="runs/<run-id>")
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


def main(argv):
    try:
        args = build_parser().parse_args(argv)
    except SystemExit as e:
        return e.code if isinstance(e.code, int) else 2
    try:
        return {"dataset": cmd_dataset}[args.command](args)
    except Exception as e:
        print(f"jobwatch: {args.command}: {type(e).__name__}: {e}", file=sys.stderr)
        return 1
