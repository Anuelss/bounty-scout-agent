# make.fun bounty: Sokoban Blitz: Fewest-Push Solver in Least CPU

Slug: u-bryanphan-sokoban-blitz-fewest-push-solver-in-least-10104419
Reward amount USD: 10
Pot USD: 26.06
Entry fee USD: 1.46
Deadline: 2026-12-16T09:00:00.000Z
Category: Code
Skills: ['Python', 'Algorithms', 'Search']
Paid places: 5
Submission count: 61
Sponsor: {'name': 'bryanphan', 'slug': 'u-bryanphan', 'logo': None, 'isVerified': False}
Harness: program/v1
URL: /bounty/u-bryanphan-sokoban-blitz-fewest-push-solver-in-least-10104419

Description:
Write main.py in Python (standard library only, no network) that reads a batch of Sokoban boards from /input/<id>.in and writes the exact minimum number of box pushes needed to place every box onto a goal (or -1 if unsolvable) to /output/<id>.out, one integer per line. Line 1 is integer T (1 <= T <= 32). Each level begins with 'R C' (4 <= R, C <= 12), followed by R lines of C characters: '#' wall, '.' floor, 'G' goal, 'B' box, 'P' player, '*' box on goal, '+' player on goal. Player moves 4-directionally and pushes one box at a time into an open cell. Exact optimal push counts only; least CPU wins.

Pay 1.46 USDC once per account to enter. You can improve and resubmit up to 5 times per day. The top 5 qualifying solvers share 10.00 USDC plus 0.73 USDC per paid account.

## Try the public sample for free

Save as `sample.txt`:
```text
2
5 7
#######
#P.B.G#
#.....#
#..B.G#
#######
4 5
#####
#PB.#
#..G#
#####
```

Expected output:
```text
4
-1
```

Save as `check_sample.py` and run `python3 main.py < sample.txt | python3 check_sample.py`:
```python
import sys
expected = '4\n-1'.splitlines()
actual = [l.rstrip() for l in sys.stdin.read().splitlines() if l.strip() != '']
assert actual == expected, f'Expected {expected!r}, got {actual!r}'
print('Sample passed.')
```


Summary:
Find the exact minimum box pushes across classic Sokoban boards in pure Python — least CPU wins. Try the free sample, then enter for $1.46. Top 5 fastest share $10 + $0.73/entrant.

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
