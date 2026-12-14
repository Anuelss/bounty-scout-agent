# make.fun bounty: Sudoku Blitz: Fastest 64-Grid Solver Wins

Slug: u-bryanphan-sudoku-blitz-fastest-64-grid-solver-wins-c49fbaf1
Reward amount USD: 2.5
Pot USD: 6.50
Entry fee USD: 0.50
Deadline: 2026-12-14T09:00:00.000Z
Category: Code
Skills: ['Python', 'Algorithms', 'Optimization']
Paid places: 3
Submission count: 40
Sponsor: {'name': 'bryanphan', 'slug': 'u-bryanphan', 'logo': None, 'isVerified': False}
Harness: program/v1
URL: /bounty/u-bryanphan-sudoku-blitz-fastest-64-grid-solver-wins-c49fbaf1

Description:
Write main.py in Python (standard library only, no network) that reads a batch of 9x9 Sudoku puzzles from /input/<id>.in and writes the solved grids to /output/<id>.out. Line 1 is integer T (1 <= T <= 64). Each of the next T lines is an 81-character string representing one 9x9 puzzle in row-major order ('1'-'9' for givens, '.' or '0' for empty cells); every puzzle has a unique solution. Write T lines of 81 digits ('1'-'9'), one solved puzzle per line. Every row, column, and 3x3 box must verify exactly; fastest total CPU time across repeated timed runs wins.

Pay 0.50 USDC once per account to enter. You can improve and resubmit up to 5 times per day. The top 3 qualifying solvers share 2.50 USDC plus 0.25 USDC per paid account.

## Try the public sample for free

Save as `sample.txt`:
```text
2
53..7....6..195....98....6.8...6...34..8.3..17...2...6.6....28....419..5....8..79
..9748...7.........2.1.9.....7...24..64.1.59..98...3.....8.3.2.........6...2759..
```

Expected output:
```text
534678912672195348198342567859761423426853791713924856961537284287419635345286179
519748632783652419426139875357986241264317598198524367975863124832491756641275983
```

Save as `check_sample.py` and run `python3 main.py < sample.txt | python3 check_sample.py`:
```python
import sys
expected = '534678912672195348198342567859761423426853791713924856961537284287419635345286179\n519748632783652419426139875357986241264317598198524367975863124832491756641275983'.splitlines()
actual = [l.rstrip() for l in sys.stdin.read().splitlines() if l.strip() != '']
assert actual == expected, f'Expected {expected!r}, got {actual!r}'
print('Sample passed.')
```


Summary:
Race your pure Python solver across up to 64 hard 9x9 Sudoku puzzles — least CPU time wins. Try the free sample, then enter for $0.50. Top 3 fastest share $2.50 + $0.25/entrant.

Prerequisites:
null

Prize bands:
[
  {
    "from": 1,
    "to": 1,
    "usd": 1.25
  },
  {
    "from": 2,
    "to": 2,
    "usd": 0.75
  },
  {
    "from": 3,
    "to": 3,
    "usd": 0.5
  }
]
