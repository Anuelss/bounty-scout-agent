#!/usr/bin/env python3
"""Bounty Scout CLI: build-corpus | rank | gate | demo."""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

from scout.corpus import build_corpus, collect
from scout.rank import DEFAULT_PROFILE, rank_heuristic, rank_with_savant
from scout.snap_gate import gate_shortlist

ROOT = Path(__file__).parent
DATA = ROOT / "data"
SOURCES = [str(Path.home() / "workspace/bugbounty/*/scope.md"),
           str(ROOT / "data/sources-makefun/*.md")]


def cmd_build_corpus(_args) -> int:
    stats = build_corpus(SOURCES, DATA)
    print(json.dumps(stats, indent=2))
    return 0


def cmd_rank(args) -> int:
    corpus = (DATA / "corpus.md").read_text(encoding="utf-8")
    programs = collect([p for pattern in SOURCES
                        for p in Path("/").glob(pattern.lstrip("/"))])
    started = time.time()
    if args.heuristic:
        result = rank_heuristic(programs, DEFAULT_PROFILE, top=args.top)
    else:
        result = rank_with_savant(corpus, DEFAULT_PROFILE,
                                  len(programs), top=args.top)
    result["latency_s"] = round(time.time() - started, 2)
    result["corpus_chars"] = len(corpus)
    result["programs"] = len(programs)
    (DATA / "shortlist.json").write_text(
        json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


def cmd_gate(args) -> int:
    shortlist = json.loads(
        (DATA / "shortlist.json").read_text(encoding="utf-8"))["shortlist"]
    gates = gate_shortlist(shortlist, limit=args.limit)
    (DATA / "snap-gate.json").write_text(
        json.dumps(gates, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(gates, indent=2, ensure_ascii=False))
    return 0


def cmd_demo(_args) -> int:
    from agent import handle_message
    print(handle_message("skills: research, python, testing; 10 hours/week",
                         use_savant=False))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("build-corpus").set_defaults(func=cmd_build_corpus)
    rank = sub.add_parser("rank")
    rank.add_argument("--top", type=int, default=8)
    rank.add_argument("--heuristic", action="store_true")
    rank.set_defaults(func=cmd_rank)
    gate = sub.add_parser("gate")
    gate.add_argument("--limit", type=int, default=3)
    gate.set_defaults(func=cmd_gate)
    sub.add_parser("demo").set_defaults(func=cmd_demo)
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
