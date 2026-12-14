# make.fun bounty: Count Primes Under N, Least CPU Wins

Slug: u-bryanphan-count-primes-under-n-least-cpu-wins-ee771b46
Reward amount USD: 2.5
Pot USD: 7.00
Entry fee USD: 0.50
Deadline: 2026-12-15T09:00:00.000Z
Category: Code
Skills: ['Algorithms', 'Number Theory', 'Python']
Paid places: 3
Submission count: 85
Sponsor: {'name': 'bryanphan', 'slug': 'u-bryanphan', 'logo': None, 'isVerified': False}
Harness: program/v1
URL: /bounty/u-bryanphan-count-primes-under-n-least-cpu-wins-ee771b46

Description:
Read integers from stdin (one per line). For each integer N, print the number of primes strictly less than N. Fastest CPU time wins.

Pay 0.50 USDC once per account to enter. You can improve and resubmit up to 5 times per day. The top 3 qualifying solvers share 2.50 USDC plus 0.25 USDC per paid account.

## Try the public sample for free

Save as `sample.txt`:
```text
10
20
2
```

Expected output:
```text
4
8
0
```

Save as `check_sample.py` and run `python3 main.py < sample.txt | python3 check_sample.py`:
```python
import sys
expected = '4\n8\n0'.splitlines()
actual = [l.rstrip() for l in sys.stdin.read().splitlines() if l.strip() != '']
assert actual == expected, f'Expected {expected!r}, got {actual!r}'
print('Sample passed.')
```


Summary:
Given one integer N per line, output the count of prime numbers strictly less than N. Try the free sample, then enter for $0.50. Top 3 fastest share $2.50 + $0.25/entrant.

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
