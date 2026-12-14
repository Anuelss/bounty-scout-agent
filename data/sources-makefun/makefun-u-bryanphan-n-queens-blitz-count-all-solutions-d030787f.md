# make.fun bounty: N-Queens Blitz: Count All Solutions

Slug: u-bryanphan-n-queens-blitz-count-all-solutions-d030787f
Reward amount USD: 10
Pot USD: 24.60
Entry fee USD: 1.46
Deadline: 2026-12-17T09:00:00.000Z
Category: Code
Skills: ['Algorithms', 'Bitwise', 'Backtracking']
Paid places: 5
Submission count: 37
Sponsor: {'name': 'bryanphan', 'slug': 'u-bryanphan', 'logo': None, 'isVerified': False}
Harness: program/v1
URL: /bounty/u-bryanphan-n-queens-blitz-count-all-solutions-d030787f

Description:
Read one integer N per line from standard input. For each N, compute and print the total number of distinct ways to place N queens on an N x N chessboard so that no two queens attack each other.

Pay 1.46 USDC once per account to enter. You can improve and resubmit up to 5 times per day. The top 5 qualifying solvers share 10.00 USDC plus 0.73 USDC per paid account.

## Try the public sample for free

Save as `sample.txt`:
```text
4
8
```

Expected output:
```text
2
92
```

Save as `check_sample.py` and run `python3 main.py < sample.txt | python3 check_sample.py`:
```python
import sys
expected = '2\n92'.splitlines()
actual = [l.rstrip() for l in sys.stdin.read().splitlines() if l.strip() != '']
assert actual == expected, f'Expected {expected!r}, got {actual!r}'
print('Sample passed.')
```


Summary:
Count all valid N-Queens placements for each board size N on stdin as fast as possible. Try the free sample, then enter for $1.46. Top 5 fastest share $10 + $0.73/entrant.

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
