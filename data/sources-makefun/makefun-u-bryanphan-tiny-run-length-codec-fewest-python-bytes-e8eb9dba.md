# make.fun bounty: Tiny Run-Length Codec: Fewest Python Bytes Wins

Slug: u-bryanphan-tiny-run-length-codec-fewest-python-bytes-e8eb9dba
Reward amount USD: 5
Pot USD: 7.40
Entry fee USD: 0.95
Deadline: 2026-12-19T09:00:00.000Z
Category: Code
Skills: ['Python', 'Compression', 'Code Golf']
Paid places: 4
Submission count: 5
Sponsor: {'name': 'bryanphan', 'slug': 'u-bryanphan', 'logo': None, 'isVerified': False}
Harness: program/v1
URL: /bounty/u-bryanphan-tiny-run-length-codec-fewest-python-bytes-e8eb9dba

Description:
Write main.py in Python that reads lines from /input/<id>.in where each line begins with 'E ' (encode) or 'D ' (decode) followed by a non-empty string of uppercase letters A-Z (or digits+letters for D). For 'E <str>', compress maximal consecutive runs of character c with length k as '<k><c>' if k > 1 else '<c>'. For 'D <str>', invert that exact encoding back to the original letters. Write one result per line to /output/<id>.out. Smallest compressed repository size in bytes wins.

Pay 0.95 USDC once per account to enter. You can improve and resubmit up to 5 times per day. The top 4 qualifying solvers share 5.00 USDC plus 0.48 USDC per paid account.

## Try the public sample for free

Save as `sample.txt`:
```text
E AAABCCDDDD
D 3AB2C4D
E XYZ
D 12A
```

Expected output:
```text
3AB2C4D
AAABCCDDDD
XYZ
AAAAAAAAAAAA
```

Save as `check_sample.py` and run `python3 main.py < sample.txt | python3 check_sample.py`:
```python
import sys
expected = '3AB2C4D\nAAABCCDDDD\nXYZ\nAAAAAAAAAAAA'.splitlines()
actual = [l.rstrip() for l in sys.stdin.read().splitlines() if l.strip() != '']
assert actual == expected, f'Expected {expected!r}, got {actual!r}'
print('Sample passed.')
```


Summary:
Encode and decode mixed run-length strings cleanly in the smallest Python repo — fewest bytes wins. Try the free sample, then enter for $0.95. Top 4 smallest share $5 + $0.48/entrant.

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
