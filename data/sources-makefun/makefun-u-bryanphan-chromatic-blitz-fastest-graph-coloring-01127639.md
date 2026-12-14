# make.fun bounty: Chromatic Blitz: Fastest Graph Coloring Solver

Slug: u-bryanphan-chromatic-blitz-fastest-graph-coloring-01127639
Reward amount USD: 10
Pot USD: 30.24
Entry fee USD: 1.75
Deadline: 2026-12-15T06:00:00.000Z
Category: Code
Skills: ['Python', 'Algorithms', 'Optimization']
Paid places: 5
Submission count: 67
Sponsor: {'name': 'bryanphan', 'slug': 'u-bryanphan', 'logo': None, 'isVerified': False}
Harness: program/v1
URL: /bounty/u-bryanphan-chromatic-blitz-fastest-graph-coloring-01127639

Description:
Write main.py in Python (standard library only, no network) that reads a batch of undirected graphs from /input/<id>.in and writes the exact chromatic number (minimum number of colors so no edge connects two same-colored vertices) to /output/<id>.out, one integer per line. Line 1 is integer T (1 <= T <= 64). Each graph begins with 'N M' (1 <= N <= 32 vertices 0..N-1, M edges), followed by M lines 'u v' (0 <= u, v < N, u != v). Exact optimal chromatic numbers only; least CPU wins.

Pay 1.75 USDC once per account to enter. You can improve and resubmit up to 5 times per day. The top 5 qualifying solvers share 10.00 USDC plus 0.88 USDC per paid account.

## Try the public sample for free

Save as `sample.txt`:
```text
2
5 5
0 1
1 2
2 3
3 4
4 0
4 6
0 1
0 2
0 3
1 2
1 3
2 3
```

Expected output:
```text
3
4
```

Save as `check_sample.py` and run `python3 main.py < sample.txt | python3 check_sample.py`:
```python
import sys
expected = '3\n4'.splitlines()
actual = [l.rstrip() for l in sys.stdin.read().splitlines() if l.strip() != '']
assert actual == expected, f'Expected {expected!r}, got {actual!r}'
print('Sample passed.')
```


Summary:
Compute the exact minimum chromatic number across up to 64 graphs in pure Python — least CPU wins. Try the free sample, then enter for $1.75. Top 5 fastest share $10 + $0.88/entrant.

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
