# make.fun bounty: Exact Cover Blitz: Fastest 64-Board Solver Wins

Slug: u-bryanphan-exact-cover-blitz-fastest-64-board-solver-8304666b
Reward amount USD: 10
Pot USD: 27.00
Entry fee USD: 1.70
Deadline: 2026-12-15T07:00:00.000Z
Category: Code
Skills: ['Python', 'Algorithms', 'Optimization']
Paid places: 5
Submission count: 68
Sponsor: {'name': 'bryanphan', 'slug': 'u-bryanphan', 'logo': None, 'isVerified': False}
Harness: program/v1
URL: /bounty/u-bryanphan-exact-cover-blitz-fastest-64-board-solver-8304666b

Description:
Write main.py in Python (standard library only, no network) that reads a batch of exact-cover instances from /input/<id>.in and writes one solution line per instance to /output/<id>.out. Line 1 is integer T (1 <= T <= 64). Each instance begins with 'R C' (1 <= R <= 64 rows, 1 <= C <= 30 columns), followed by R lines where line i (0-indexed) lists the space-separated 0-based column indices covered by row i. Choose a subset of rows covering every column 0..C-1 exactly once. Print the lexicographically smallest sorted space-separated row indices, or -1 if no exact cover exists. Exact verification only; fastest total CPU time wins.

Pay 1.70 USDC once per account to enter. You can improve and resubmit up to 5 times per day. The top 5 qualifying solvers share 10.00 USDC plus 0.85 USDC per paid account.

## Try the public sample for free

Save as `sample.txt`:
```text
2
6 7
0 3 6
0 3
3 4 6
2 4 5
1 2 5 6
1 6
3 3
0 1
1 2
0 2
```

Expected output:
```text
1 3 5
-1
```

Save as `check_sample.py` and run `python3 main.py < sample.txt | python3 check_sample.py`:
```python
import sys
expected = '1 3 5\n-1'.splitlines()
actual = [l.rstrip() for l in sys.stdin.read().splitlines() if l.strip() != '']
assert actual == expected, f'Expected {expected!r}, got {actual!r}'
print('Sample passed.')
```


Summary:
Solve batches of up to 64 exact-cover constraint matrices in pure Python — least CPU time wins. Try the free sample, then enter for $1.70. Top 5 fastest share $10 + $0.85/entrant.

Prerequisites:
null

Prize bands:
[
  {
    "from": 1,
    "to": 1,
    "usd": 3.5
  },
  {
    "from": 2,
    "to": 2,
    "usd": 2.2
  },
  {
    "from": 3,
    "to": 3,
    "usd": 1.5
  },
  {
    "from": 4,
    "to": 5,
    "usd": 1.4
  }
]
