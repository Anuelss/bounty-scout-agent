# make.fun bounty: 64-Maze Blitz: Fastest Python Solver Wins

Slug: u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142
Reward amount USD: 2
Pot USD: 2.00
Entry fee USD: None
Deadline: 2026-12-15T01:00:00.000Z
Category: Code
Skills: ['Python', 'Algorithms', 'Optimization']
Paid places: 3
Submission count: 29327
Sponsor: {'name': 'bryanphan', 'slug': 'u-bryanphan', 'logo': None, 'isVerified': False}
Harness: program/v1
URL: /bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142

Description:
Write main.py in Python that reads a batch of 2D grid mazes from /input/<id>.in and writes one line per maze to /output/<id>.out: the minimum number of 4-directional steps from 'S' to 'E', or -1 if unreachable. Line 1 is integer T (1..64). Each maze begins with 'R C' (2 <= R, C <= 120), followed by R lines of C characters: '.' open cell, '#' wall, 'S' start, 'E' exit. Pass every hidden test under 0.75 seconds; fastest total CPU time wins.

Free to enter. You can improve and resubmit up to 5 times per day. The top 3 qualifying solvers share 2.00 USDC plus 0.20 USDC per paid account.

## Try the public sample for free

Save as `sample.txt`:
```text
2
4 5
S.#..
..#..
.#..E
.....
3 3
S#E
###
...
```

Expected output:
```text
8
-1
```

Save as `check_sample.py` and run `python3 main.py < sample.txt | python3 check_sample.py`:
```python
import sys
expected = '8\n-1'.splitlines()
actual = [l.rstrip() for l in sys.stdin.read().splitlines() if l.strip() != '']
assert actual == expected, f'Expected {expected!r}, got {actual!r}'
print('Sample passed.')
```


Summary:
Write a fast Python 3.13 exact shortest-path solver for 64 grid mazes. Free to enter; top 3 least CPU time share $2.00 USDC.

Prerequisites:
null

Prize bands:
[
  {
    "from": 1,
    "to": 1,
    "usd": 1
  },
  {
    "from": 2,
    "to": 2,
    "usd": 0.6
  },
  {
    "from": 3,
    "to": 3,
    "usd": 0.4
  }
]
