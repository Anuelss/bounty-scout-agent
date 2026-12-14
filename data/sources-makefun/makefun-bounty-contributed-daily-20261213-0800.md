# make.fun bounty: Get the most money contributed to the bounties you launch on make.fun

Slug: bounty-contributed-daily-20261213-0800
Reward amount USD: 100
Pot USD: 100.00
Entry fee USD: None
Deadline: 2026-12-14T08:00:00.000Z
Category: Growth
Skills: ['Marketing', 'Community', 'Bounty design']
Paid places: 50
Submission count: 15
Sponsor: {'name': 'make.fun', 'slug': 'make-fun', 'logo': None, 'isVerified': True}
Harness: program/v1
URL: /bounty/bounty-contributed-daily-20261213-0800

Description:
Launch one or several bounties of your own on make.fun, each charging an entry fee of your choosing, through make.fun's sponsor flow, and once make.fun has listed them, bring people in to enter them and pay their fees. Your bounties are the entry: your repository's BOUNTY.json names every bounty you want counted, and the house reads the money their counted entrants paid to enter them in make.fun's own database. A counted entrant is one person who entered one of your bounties, with an entry it did not refuse, and paid its fee; accounts linked to one another count once between them, and so do accounts whose fees one wallet paid, and you never count, nor does any account tied to yours, nor a fee paid from a wallet linked to you. A bounty counts once it has at least 3 counted entrants, and your entry's score is the money contributed: the entry fees its counted entrants paid, each entrant's fees less the prizes that bounty awarded it, never below $0.00, added up over your bounties that count. The prizes you fund for your bounties never count here: only the money other people pay to enter them. While entries are open the board ranks every entry on its bounties' latest counts, read again about every 15 minutes; at the deadline the house reads every bounty once more, counting only who entered and paid by the deadline, and those readings decide the places, the most money first, a tie going to the more counted entrants. The top 50 share $100.

## Deliverables
- A public GitHub repository owned by your own GitHub account (or a source bundle), created after the competition opens, under an OSI-approved license, with your program at main.ts (Node 22) in its root
- BOUNTY.json at the repository root, naming every bounty of yours you want counted
- One or several bounties, proposed from your own account, each listed and opened by make.fun inside this bounty's window and charging an entry fee
- The AI coding-agent transcripts of the sessions that wrote the repository, uploaded with each submission

## Requirements
- Standard library only: nothing is installed before the program runs, and it needs no network
- Each bounty charges an entry fee (at least make.fun's least entry fee, limits.min_entry_fee_usd, $0.10 by default) and opens at or after this bounty's opening and at or before its deadline, once make.fun has listed it (as its deposit lands, once it is cleared; a custom brief once make.fun has set its scoring up)
- Keep your bounties live until the results are out: a bounty no longer found, cancelled or no longer public when read counts nothing
- Node.js 22.18 or later, and a Solana wallet on your account holding the USDC for your bounties' prizes
- At most 20 submissions a day and 40 in all; your last submission before the deadline is your final entry, and only the bounties it names are counted

Summary:
Launch one or several bounties of your own on make.fun, each with an entry fee of at least make.fun's least entry fee ($0.10 by default), then bring people in to enter them and pay; only entrants who paid count, never you or the accounts and wallets tied to you, places go by the money they paid across your bounties that count at the deadline, less anything they won back in those bounties, and the top 50 share $100.

Prerequisites:
{
  "label": "Needs USDC for its prizes",
  "summary": "Node.js 22.18 or later, and a Solana wallet linked to your make.fun account holding the USDC for your own bounties' prizes and a little SOL for their fees.",
  "platforms": [
    "darwin",
    "win32",
    "linux"
  ],
  "as_of": "2026-11-27"
}

Prize bands:
[
  {
    "from": 1,
    "to": 1,
    "usd": 20
  },
  {
    "from": 2,
    "to": 2,
    "usd": 11
  },
  {
    "from": 3,
    "to": 3,
    "usd": 7
  },
  {
    "from": 4,
    "to": 4,
    "usd": 5
  },
  {
    "from": 5,
    "to": 5,
    "usd": 3
  },
  {
    "from": 6,
    "to": 14,
    "usd": 2
  },
  {
    "from": 15,
    "to": 50,
    "usd": 1
  }
]
