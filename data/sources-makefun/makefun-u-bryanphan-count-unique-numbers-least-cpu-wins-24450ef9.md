# make.fun bounty: Count Unique Numbers, Least CPU Wins

Slug: u-bryanphan-count-unique-numbers-least-cpu-wins-24450ef9
Reward amount USD: 5
Pot USD: 6.92
Entry fee USD: 0.95
Deadline: 2026-12-19T09:00:00.000Z
Category: Code
Skills: ['Python', 'Algorithms', 'Optimization']
Paid places: 4
Submission count: 8
Sponsor: {'name': 'bryanphan', 'slug': 'u-bryanphan', 'logo': None, 'isVerified': False}
Harness: program/v1
URL: /bounty/u-bryanphan-count-unique-numbers-least-cpu-wins-24450ef9

Description:
Given an integer N on the first line followed by N integers (separated by whitespace), output a single integer: the number of distinct values.

Pay 0.95 USDC once per account to enter. You can improve and resubmit up to 5 times per day. The top 4 qualifying solvers share 5.00 USDC plus 0.48 USDC per paid account.

## Try the public sample for free

Save as `sample.txt`:
```text
5
10
20
10
30
20
```

Expected output:
```text
3
```

Save as `check_sample.py` and run `python3 main.py < sample.txt | python3 check_sample.py`:
```python
import sys
expected = '3'.splitlines()
actual = [l.rstrip() for l in sys.stdin.read().splitlines() if l.strip() != '']
assert actual == expected, f'Expected {expected!r}, got {actual!r}'
print('Sample passed.')
```


Summary:
Read a list of integers from stdin and print the exact count of distinct values as fast as possible. Try the free sample, then enter for $0.95. Top 4 fastest share $5 + $0.48/entrant.

Prerequisites:
null

Prize bands:
[
  {
    "from": 1,
    "to": 1,
    "usd": 1.6
  },
  {
    "from": 2,
    "to": 2,
    "usd": 1.25
  },
  {
    "from": 3,
    "to": 3,
    "usd": 1.1
  },
  {
    "from": 4,
    "to": 4,
    "usd": 1.05
  }
]
