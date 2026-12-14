# make.fun bounty: Shortest-Path Maze: Fastest Solver Wins

Slug: u-bryanphan-shortest-path-maze-fastest-solver-wins-1822d5b2
Reward amount USD: 10
Pot USD: 14.40
Entry fee USD: 1.75
Deadline: 2026-12-21T09:00:00.000Z
Category: Code
Skills: ['Algorithms', 'Graph Search', 'Python']
Paid places: 5
Submission count: 6
Sponsor: {'name': 'bryanphan', 'slug': 'u-bryanphan', 'logo': None, 'isVerified': False}
Harness: program/v1
URL: /bounty/u-bryanphan-shortest-path-maze-fastest-solver-wins-1822d5b2

Description:
The first line contains two integers R and C (rows and columns). The next R lines each contain C characters: '#' for walls, '.' for open cells, 'S' for start, and 'E' for exit. Print the minimum number of 4-directional steps from S to E, or -1 if unreachable.

Pay 1.75 USDC once per account to enter. You can improve and resubmit up to 5 times per day. The top 5 qualifying solvers share 10.00 USDC plus 0.88 USDC per paid account.

## Try the public sample for free

Save as `sample.txt`:
```text
5 5
S.#..
..#..
#.#.#
....E
#####
```

Expected output:
```text
7
```

Save as `check_sample.py` and run `python3 main.py < sample.txt | python3 check_sample.py`:
```python
import sys
expected = '7'.splitlines()
actual = [l.rstrip() for l in sys.stdin.read().splitlines() if l.strip() != '']
assert actual == expected, f'Expected {expected!r}, got {actual!r}'
print('Sample passed.')
```


Summary:
Find the minimum number of steps from S to E in a 2D grid maze. Try the free sample, then enter for $1.75. Top 5 fastest share $10 + $0.88/entrant.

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
