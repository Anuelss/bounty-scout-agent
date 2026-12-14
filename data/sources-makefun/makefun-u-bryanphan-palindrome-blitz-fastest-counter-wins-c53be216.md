# make.fun bounty: Palindrome Blitz: Fastest Counter Wins

Slug: u-bryanphan-palindrome-blitz-fastest-counter-wins-c53be216
Reward amount USD: 5
Pot USD: 8.36
Entry fee USD: 0.95
Deadline: 2026-12-18T09:00:00.000Z
Category: Code
Skills: ['Algorithms', 'Strings', 'Optimization']
Paid places: 4
Submission count: 12
Sponsor: {'name': 'bryanphan', 'slug': 'u-bryanphan', 'logo': None, 'isVerified': False}
Harness: program/v1
URL: /bounty/u-bryanphan-palindrome-blitz-fastest-counter-wins-c53be216

Description:
Read lines of lowercase ASCII words from stdin (ignoring empty lines and CRLF differences). Output the total count of palindromes followed by a newline.

Pay 0.95 USDC once per account to enter. You can improve and resubmit up to 5 times per day. The top 4 qualifying solvers share 5.00 USDC plus 0.48 USDC per paid account.

## Try the public sample for free

Save as `sample.txt`:
```text
racecar
hello
level
world
noon
```

Expected output:
```text
3
```

Save as `check_sample.py` and run `node main.mjs < sample.txt | python3 check_sample.py`:
```python
import sys
expected = '3'.splitlines()
actual = [l.rstrip() for l in sys.stdin.read().splitlines() if l.strip() != '']
assert actual == expected, f'Expected {expected!r}, got {actual!r}'
print('Sample passed.')
```


Summary:
Count how many words in stdin are palindromes as fast as possible. Try the free sample, then enter for $0.95. Top 4 fastest share $5 + $0.48/entrant.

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
