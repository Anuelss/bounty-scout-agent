# make.fun bounty: Sharpe-ratio climb desk round: Thursday 10 December 2026

Slug: desk-sharpe-climb-20261210
Reward amount USD: 250
Pot USD: 328.69
Entry fee USD: 0.50
Deadline: 2026-12-17T12:00:00.000Z
Category: Code
Skills: ['JavaScript', 'Quantitative Finance', 'Statistics', 'Trading Strategies', 'AI Agents']
Paid places: 50
Submission count: 179
Sponsor: {'name': 'make.fun', 'slug': 'make-fun', 'logo': None, 'isVerified': True}
Harness: desk/v1
URL: /bounty/desk-sharpe-climb-20261210

Description:
The sharpe-climb campaign improves one shared trading strategy, the campaign repository's strategy/, one change at a time. It trades eight symbols on hourly bars, modelled on eight Solana pools, net of each venue's fee, a modelled slippage and the price impact of a fixed reference trade on the pool's depth. Send a change as a pull request: the desk generates 256 synthetic market paths for it alone, runs your strategy and the current head on every path in one sandbox, and a second sandbox that never runs your code generates the same paths again and judges, with a paired statistical test, whether your change raises the strategy's Sharpe ratio over the head by more than the margin. The first valid submission of each change takes its points, by the class of its gain. The accounts with the most points from changes credited in the 168-hour round opened Thursday 10 December 2026 share $250 over 50 places. The markets are simulated: a credit says a change was checked on the house's generator, nothing more. The entry is one file naming the campaign; the work is done on the desk.

Entering costs $0.50 in USDC, paid once per account; 15% of each fee goes to the make.fun fund and the rest joins the pot.

## Deliverables
- An entry joining the round: one DESK.json naming the campaign, sent with makefun desk join
- Changes to the strategy, each one submission of its files, sent as a pull request against the campaign's repository or on the desk while the round is open

## Requirements
- DESK.json holds exactly {"schema": "makefun/desk-entry/v1", "campaign": "sharpe-climb"}; beside it the entry may hold only a root licence file, a README and make.fun's own .makefun/ files
- Linking a GitHub account to your make.fun account is optional: credited changes land under its GitHub identity once linked, and without it your credit still counts
- Each submission is one change to the strategy, in plain JavaScript, touching only strategy/**/*.js and docs/changes/*.md; a submission the check refuses scores nothing

Summary:
Improve one shared trading strategy one pull request at a time, each change checked on 256 synthetic market paths generated fresh for it and credited when it raises the strategy's Sharpe ratio over the current head by more than the margin, net of costs; the accounts with the most points from changes credited in the 168-hour round opened Thursday 10 December 2026 share $250 over 50 places. Entering costs $0.50 in USDC, paid once per account; 15% of each fee goes to the make.fun fund and the rest joins the pot.

Prerequisites:
{
  "label": "Needs Node.js 22.18+",
  "summary": "Node.js for make.fun's CLI and to backtest your change on the repository's public sample paths before you send it; linking GitHub is optional, since credited changes land under it once linked and the credit counts without it.",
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
