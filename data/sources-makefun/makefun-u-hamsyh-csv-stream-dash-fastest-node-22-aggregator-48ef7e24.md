# make.fun bounty: CSV Stream Dash: Fastest Node 22 Aggregator Wins

Slug: u-hamsyh-csv-stream-dash-fastest-node-22-aggregator-48ef7e24
Reward amount USD: 5
Pot USD: 11.24
Entry fee USD: 0.95
Deadline: 2026-12-19T05:00:00.000Z
Category: Code
Skills: []
Paid places: 4
Submission count: 31
Sponsor: {'name': 'hamsyh', 'slug': 'u-hamsyh', 'logo': None, 'isVerified': False}
Harness: program/v1
URL: /bounty/u-hamsyh-csv-stream-dash-fastest-node-22-aggregator-48ef7e24

Description:
Entrants build one Node 22 program in its own repository, standard library only, with no network access. It reads a large ASCII CSV dataset of transaction rows in the format key,amount, where key is a short alphanumeric identifier holding no commas or quotes and amount is a signed 32-bit integer. For every distinct key it computes four exact statistics: count, sum, min and max of amount. It writes one line per key, sorted in ascending ASCII lexicographical order, in the form key,count,sum,min,max. Entries are graded offline by make.fun on hidden test suits written from the brief; every output must match the exact reference aggregation. Among the entries that pass every hidden test, the least CPU time over repeated timed runs wins, measured net of a do-nothing control entry timed beside them, and a later entry passes an earlier one only if it is faster with 95% confidence. Grading is deterministic and identical for every entry.

Summary:
Write a Node 22 program that aggregates key,amount rows into count, sum, min and max per key and prints them sorted. Entries that match the exact reference output are ranked by CPU time over repeated timed runs.

Prerequisites:
null

Prize bands:
[
  {
    "from": 1,
    "to": 1,
    "usd": 2.5
  },
  {
    "from": 2,
    "to": 2,
    "usd": 1.25
  },
  {
    "from": 3,
    "to": 3,
    "usd": 0.75
  },
  {
    "from": 4,
    "to": 4,
    "usd": 0.5
  }
]
