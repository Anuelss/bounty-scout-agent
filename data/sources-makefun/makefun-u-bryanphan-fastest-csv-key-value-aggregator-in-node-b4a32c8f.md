# make.fun bounty: Fastest CSV Key-Value Aggregator in Node

Slug: u-bryanphan-fastest-csv-key-value-aggregator-in-node-b4a32c8f
Reward amount USD: 2.5
Pot USD: 5.75
Entry fee USD: 0.50
Deadline: 2026-12-15T09:00:00.000Z
Category: Code
Skills: ['JavaScript', 'Performance', 'Data']
Paid places: 3
Submission count: 25
Sponsor: {'name': 'bryanphan', 'slug': 'u-bryanphan', 'logo': None, 'isVerified': False}
Harness: program/v1
URL: /bounty/u-bryanphan-fastest-csv-key-value-aggregator-in-node-b4a32c8f

Description:
Write main.mjs in Node reading CSV lines '<key>,<int>' (no header, ASCII key without commas, signed 32-bit integer) from /input/<id>.in and writing '<key> <sum>' to /output/<id>.out sorted by key lexicographically ascending. Ignore empty lines. Pass every hidden test under 0.75s using standard library only; lowest total CPU time wins.

Pay 0.50 USDC once per account to enter. You can improve and resubmit up to 5 times per day. The top 3 qualifying solvers share 2.50 USDC plus 0.25 USDC per paid account.

## Try the public sample for free

Save as `sample.txt`:
```text
sol,120
btc,-40
sol,80
eth,15
btc,90
```

Expected output:
```text
btc 50
eth 15
sol 200
```

Save as `check_sample.py` and run `node main.mjs < sample.txt | python3 check_sample.py`:
```python
import sys
expected = 'btc 50\neth 15\nsol 200'.splitlines()
actual = [l.rstrip() for l in sys.stdin.read().splitlines() if l.strip() != '']
assert actual == expected, f'Expected {expected!r}, got {actual!r}'
print('Sample passed.')
```


Summary:
Group and sum millions of 'key,integer' CSV rows in pure Node — least CPU wins. Try the free sample, then enter for $0.50. Top 3 fastest share $2.50 + $0.25/entrant.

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
