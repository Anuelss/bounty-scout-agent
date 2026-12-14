# make.fun bounty: Tiny Log Stats: Fewest Python Bytes Wins

Slug: u-bryanphan-tiny-log-stats-fewest-python-bytes-wins-673bcae2
Reward amount USD: 5
Pot USD: 9.80
Entry fee USD: 0.95
Deadline: 2026-12-18T09:00:00.000Z
Category: Code
Skills: ['Python', 'Algorithms', 'Code Golf']
Paid places: 4
Submission count: 19
Sponsor: {'name': 'bryanphan', 'slug': 'u-bryanphan', 'logo': None, 'isVerified': False}
Harness: program/v1
URL: /bounty/u-bryanphan-tiny-log-stats-fewest-python-bytes-wins-673bcae2

Description:
Write main.py in Python that reads JSON-lines records from /input/<id>.in (each line is a JSON object with string key 'k' and integer value 'v') and writes aggregated results sorted lexicographically by 'k' to /output/<id>.out, one line per distinct key: '<k> <count> <sum> <min> <max>'. Ignore empty lines. All hidden tests must match exactly; smallest compressed repository size in bytes wins.

Pay 0.95 USDC once per account to enter. You can improve and resubmit up to 5 times per day. The top 4 qualifying solvers share 5.00 USDC plus 0.48 USDC per paid account.

## Try the public sample for free

Save as `sample.txt`:
```text
{"k":"b","v":10}
{"k":"a","v":-3}
{"k":"b","v":4}
{"k":"a","v":7}
```

Expected output:
```text
a 2 4 -3 7
b 2 14 4 10
```

Save as `check_sample.py` and run `python3 main.py < sample.txt | python3 check_sample.py`:
```python
import sys
expected = 'a 2 4 -3 7\nb 2 14 4 10'.splitlines()
actual = [l.rstrip() for l in sys.stdin.read().splitlines() if l.strip() != '']
assert actual == expected, f'Expected {expected!r}, got {actual!r}'
print('Sample passed.')
```


Summary:
Group JSON log streams into exact count, sum, min, and max stats in the fewest Python bytes. Try the free sample, then enter for $0.95. Top 4 smallest share $5 + $0.48/entrant.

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
