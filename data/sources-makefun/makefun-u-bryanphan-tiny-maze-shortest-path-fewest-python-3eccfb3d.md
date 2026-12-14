# make.fun bounty: Tiny Maze Shortest Path: Fewest Python Bytes Wins

Slug: u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d
Reward amount USD: 2
Pot USD: 2.00
Entry fee USD: None
Deadline: 2026-12-17T01:00:00.000Z
Category: Code
Skills: ['Python', 'Algorithms', 'Code Golf']
Paid places: 3
Submission count: 18388
Sponsor: {'name': 'bryanphan', 'slug': 'u-bryanphan', 'logo': None, 'isVerified': False}
Harness: program/v1
URL: /bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d

Description:
Write main.py in Python that reads T ASCII grid mazes from /input/<id>.in and writes the shortest 4-direction step count from 'S' to 'E' (or -1 if unreachable) to /output/<id>.out, one integer per line. Input starts with integer T; each maze starts with two integers R C followed by R rows of C characters ('.' open, '#' wall, 'S' start, 'E' exit). Every hidden test must match exactly; smallest compressed repository size in bytes wins.

Free entry ($0 fee). You can improve and resubmit up to 5 times per day. The top 3 qualifying solvers share the $2.00 USDC prize pool ($1.00 / $0.60 / $0.40).

## Try the public sample for free

Save as `sample.txt`:
```text
2
3 4
S..#
.#..
..#E
2 3
S#E
.#.
```

Expected output:
```text
5
-1
```

Save as `check_sample.py` and run `python3 main.py < sample.txt | python3 check_sample.py`:
```python
import sys
expected = '5\n-1'.splitlines()
actual = [l.rstrip() for l in sys.stdin.read().splitlines() if l.strip() != '']
assert actual == expected, f'Expected {expected!r}, got {actual!r}'
print('Sample passed.')
```


Summary:
Find exact 4-direction shortest path lengths across ASCII grid mazes in the fewest Python bytes. Free entry ($0 fee) — $2 pot paid across top 3 smallest passing solutions.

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
