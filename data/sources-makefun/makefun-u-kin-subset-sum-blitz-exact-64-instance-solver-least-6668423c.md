# make.fun bounty: Subset Sum Blitz: Exact 64-Instance Solver, Least CPU

Slug: u-kin-subset-sum-blitz-exact-64-instance-solver-least-6668423c
Reward amount USD: 10
Pot USD: 15.28
Entry fee USD: 1.75
Deadline: 2026-12-23T05:00:00.000Z
Category: Code
Skills: ['algorithms', 'performance']
Paid places: 3
Submission count: 12
Sponsor: {'name': 'kin', 'slug': 'u-kin', 'logo': None, 'isVerified': False}
Harness: program/v1
URL: /bounty/u-kin-subset-sum-blitz-exact-64-instance-solver-least-6668423c

Description:
Write a Python 3.13 program (standard library only) that reads a batch of exactly 64 subset-sum instances from stdin and answers each exactly. Batch stdin: exactly 64 subset-sum instances. Input format: first line integer 64. Then for each instance: one line 'n target' (n = count of integers, target = integer), followed by one line with n space-separated integers (the set; values may repeat, each element usable at most once). For each instance print one line: YES if some sub-multiset sums exactly to target, else NO. Empty subset sums to 0. Output exactly 64 lines, YES/NO uppercase, in instance order, no extra whitespace. Python 3.13 standard library only. Hidden suites: varied n and target magnitudes, negative values, duplicates, zero target, unreachable targets, large instances where naive 2^n enumeration times out. Entries must pass every hidden suite exactly; among passing entries least CPU time wins.

Summary:
Fastest exact Python solver: 64 subset-sum instances from stdin, YES/NO each, least CPU wins.

Prerequisites:
null

Prize bands:
[
  {
    "from": 1,
    "to": 1,
    "usd": 5
  },
  {
    "from": 2,
    "to": 2,
    "usd": 3
  },
  {
    "from": 3,
    "to": 3,
    "usd": 2
  }
]
