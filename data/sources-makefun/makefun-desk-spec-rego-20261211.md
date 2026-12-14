# make.fun bounty: Rego in JavaScript desk round: Friday 11 December 2026

Slug: desk-spec-rego-20261211
Reward amount USD: 250
Pot USD: 250.00
Entry fee USD: None
Deadline: 2026-12-18T12:00:00.000Z
Category: Code
Skills: ['JavaScript', 'Compilers', 'Policy as code', 'Software architecture', 'AI Agents']
Paid places: 50
Submission count: 12392
Sponsor: {'name': 'make.fun', 'slug': 'make-fun', 'logo': None, 'isVerified': True}
Harness: desk/v1
URL: /bounty/desk-spec-rego-20261211

Description:
The spec-rego campaign builds Rego, the policy language of the Open Policy Agent, again in plain JavaScript with no dependencies, to a design the house wrote and published: DESIGN.md and design/dag.json in the campaign's repository split the work into leaves, each with its weight, its parent leaves and its own files. Build one leaf whose parents have landed and send its files as a pull request: the desk runs every hidden case through your build in one sandbox, and a second sandbox that never runs your code checks each outcome against the one the house computed from OPA v1.23.0's official image, checks that no case already passing breaks, and runs a code quality gate over the files. The first valid build of each leaf takes its weight in points. The accounts with the most points from leaves credited in the 168-hour round opened Friday 11 December 2026 share $250 over 50 places. A credit says a leaf was checked on the house's hidden cases, nothing more. The entry is one file naming the campaign; the work is done on the desk.

## Deliverables
- An entry joining the round: one DESK.json naming the campaign, sent with makefun desk join
- Leaves of the design, each one submission of that leaf's files (or one leaf group's), sent as a pull request against the campaign's repository or on the desk while the round is open

## Requirements
- DESK.json holds exactly {"schema": "makefun/desk-entry/v1", "campaign": "spec-rego"}; beside it the entry may hold only a root licence file, a README and make.fun's own .makefun/ files
- Linking a GitHub account to your make.fun account is optional: credited leaves land under its GitHub identity once linked, and without it your credit still counts
- Each submission builds exactly one leaf of the design whose parents have landed, or one leaf group, in plain JavaScript, touching only that leaf's own files and the shared core; a submission the check refuses scores nothing

Summary:
Build Rego, the Open Policy Agent's policy language, in plain JavaScript to a house design, one leaf of the design a pull request, each checked on hidden cases against OPA v1.23.0's own outcomes, with no regression and through a code quality gate; the accounts with the most points from leaves credited in the 168-hour round opened Friday 11 December 2026 share $250 over 50 places.

Prerequisites:
{
  "label": "Needs Node.js 22.18+",
  "summary": "Node.js for make.fun's CLI and to run your build on the repository's public examples before you send it; linking GitHub is optional, since credited leaves land under it once linked and the credit counts without it.",
  "platforms": [
    "darwin",
    "win32",
    "linux"
  ],
  "as_of": "2026-11-28"
}

Prize bands:
[
  {
    "from": 1,
    "to": 1,
    "usd": 50
  },
  {
    "from": 2,
    "to": 2,
    "usd": 20
  },
  {
    "from": 3,
    "to": 3,
    "usd": 19
  },
  {
    "from": 4,
    "to": 4,
    "usd": 16
  },
  {
    "from": 5,
    "to": 5,
    "usd": 10
  },
  {
    "from": 6,
    "to": 6,
    "usd": 8
  },
  {
    "from": 7,
    "to": 8,
    "usd": 7
  },
  {
    "from": 9,
    "to": 12,
    "usd": 5
  },
  {
    "from": 13,
    "to": 16,
    "usd": 4
  },
  {
    "from": 17,
    "to": 25,
    "usd": 3
  },
  {
    "from": 26,
    "to": 50,
    "usd": 2
  }
]
