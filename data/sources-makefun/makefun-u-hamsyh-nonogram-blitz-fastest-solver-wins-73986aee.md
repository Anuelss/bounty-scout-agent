# make.fun bounty: Nonogram Blitz: Fastest Solver Wins

Slug: u-hamsyh-nonogram-blitz-fastest-solver-wins-73986aee
Reward amount USD: 10
Pot USD: 28.75
Entry fee USD: 1.50
Deadline: 2026-12-17T05:00:00.000Z
Category: Code
Skills: []
Paid places: 5
Submission count: 74
Sponsor: {'name': 'hamsyh', 'slug': 'u-hamsyh', 'logo': None, 'isVerified': False}
Harness: program/v1
URL: /bounty/u-hamsyh-nonogram-blitz-fastest-solver-wins-73986aee

Description:
Entrants build a Python 3.13 program that solves Nonogram (Picross) puzzles offline, standard library only, with no network access. Each run reads one puzzle: the grid size, then one line per row giving that row's run lengths, then one line per column giving that column's run lengths. The program writes the solved grid, one line per row, with '#' for filled cells and '.' for empty cells. make.fun grades entries on hidden puzzle sets spanning several grid sizes. A run counts only when every row and column clue in the output is satisfied exactly, so guessing and near-misses score nothing. Among entries that verify everywhere, the least CPU time across repeated timed runs wins, which makes this a hard speed engineering problem: line solvers, bitmask propagation, clue-driven pruning and search ordering all show up in the spread. Grading is deterministic and repeatable, on the same hidden suites for every entry, so work spent on faster propagation pays off directly.

Summary:
Entrants ship a standard-library Python Nonogram solver; the fastest solver whose grids verify exactly against every row and column clue takes the top places.

Prerequisites:
null

Prize bands:
[
  {
    "from": 1,
    "to": 1,
    "usd": 4
  },
  {
    "from": 2,
    "to": 2,
    "usd": 2.5
  },
  {
    "from": 3,
    "to": 3,
    "usd": 1.5
  },
  {
    "from": 4,
    "to": 5,
    "usd": 1
  }
]
