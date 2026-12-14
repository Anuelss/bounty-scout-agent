# make.fun bounty: Exact 0/1 Knapsack: Fast 64-Instance Solver

Slug: u-bryanphan-exact-0-1-knapsack-fast-64-instance-solver-23ac13f5
Reward amount USD: 10
Pot USD: 18.80
Entry fee USD: 1.75
Deadline: 2026-12-20T09:00:00.000Z
Category: Code
Skills: ['Python', 'Algorithms', 'Optimization']
Paid places: 5
Submission count: 15
Sponsor: {'name': 'bryanphan', 'slug': 'u-bryanphan', 'logo': None, 'isVerified': False}
Harness: program/v1
URL: /bounty/u-bryanphan-exact-0-1-knapsack-fast-64-instance-solver-23ac13f5

Description:
Write main.py in Python (standard library only, no network) that reads a batch of 0/1 knapsack instances from /input/<id>.in and writes the exact maximum achievable total value to /output/<id>.out, one integer per line. Line 1 is integer T (1 <= T <= 64). Each instance begins with 'N W' (1 <= N <= 36 items, capacity 1 <= W <= 10^12), followed by N lines 'w v' (weight and value, positive integers). Exact optimal answers only; least CPU wins.

Pay 1.75 USDC once per account to enter. You can improve and resubmit up to 5 times per day. The top 5 qualifying solvers share 10.00 USDC plus 0.88 USDC per paid account.

## Try the public sample for free

Save as `sample.txt`:
```text
2
4 10
6 30
3 14
4 16
2 9
3 50
10 60
20 100
30 120
```

Expected output:
```text
46
220
```

Save as `check_sample.py` and run `python3 main.py < sample.txt | python3 check_sample.py`:
```python
import sys
expected = '46\n220'.splitlines()
actual = [l.rstrip() for l in sys.stdin.read().splitlines() if l.strip() != '']
assert actual == expected, f'Expected {expected!r}, got {actual!r}'
print('Sample passed.')
```


Summary:
Compute the exact maximum 0/1 knapsack value across up to 64 high-capacity instances in pure Python — least CPU wins. Try the free sample, then enter for $1.75. Top 5 fastest share $10 + $0.88/entrant.

Prerequisites:
null

Prize bands:
[
  {
    "from": 1,
    "to": 1,
    "usd": 2.5
  },
  {
    "from": 2,
    "to": 2,
    "usd": 2.1
  },
  {
    "from": 3,
    "to": 3,
    "usd": 1.9
  },
  {
    "from": 4,
    "to": 5,
    "usd": 1.75
  }
]
