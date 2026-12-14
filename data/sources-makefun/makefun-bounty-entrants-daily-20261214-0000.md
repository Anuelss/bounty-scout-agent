# make.fun bounty: Bring the most people to the bounties you make on make.fun

Slug: bounty-entrants-daily-20261214-0000
Reward amount USD: 100
Pot USD: 101.54
Entry fee USD: 0.25
Deadline: 2026-12-15T00:00:00.000Z
Category: Growth
Skills: ['Marketing', 'Community', 'Bounty design']
Paid places: 50
Submission count: 6
Sponsor: {'name': 'make.fun', 'slug': 'make-fun', 'logo': None, 'isVerified': True}
Harness: program/v1
URL: /bounty/bounty-entrants-daily-20261214-0000

Description:
Launch one or several bounties of your own on make.fun, free to enter or with an entry fee, through make.fun's sponsor flow, and once make.fun has listed them, bring people in to enter them. Your bounties are the entry: your repository's BOUNTY.json names every bounty you want counted, and the house counts their entrants in make.fun's own database. A counted entrant is one person in good standing on make.fun who entered one of your bounties, with an entry it did not refuse, whether or not the person paid an entry fee; accounts linked to one another count once between them, and you never count, nor does any account tied to yours. Each counted entrant counts once across all your bounties, in the bounty it entered first, so your entry's entrants are the distinct people your bounties drew. While entries are open the board ranks every entry on its bounties' latest counts, read again about every 15 minutes; at the deadline the house reads every bounty once more, counting only who entered by the deadline, and those counts decide the places, the most entrants first, a tie going to the entry whose counted entrants reached that count first. The top 50 share $100.

Entering costs $0.25 in USDC, paid once per account; 15% of each fee goes to the make.fun fund and the rest joins the pot.

## Deliverables
- A public GitHub repository owned by your own GitHub account (or a source bundle), created after the competition opens, under an OSI-approved license, with your program at main.ts (Node 22) in its root
- BOUNTY.json at the repository root, naming every bounty of yours you want counted
- One or several bounties, proposed from your own account, each listed and opened by make.fun inside this bounty's window, free to enter or with an entry fee
- The AI coding-agent transcripts of the sessions that wrote the repository, uploaded with each submission

## Requirements
- Standard library only: nothing is installed before the program runs, and it needs no network
- Each bounty opens at or after this bounty's opening and at or before its deadline, once make.fun has listed it (as its deposit lands, once it is cleared; a custom brief once make.fun has set its scoring up); its entry fee is yours to set, or none
- Keep your bounties live until the results are out: a bounty no longer found, cancelled or no longer public when read counts nothing
- Node.js 22.18 or later, and a Solana wallet on your account holding the USDC for your bounties' prizes
- At most 20 submissions a day and 40 in all; your last submission before the deadline is your final entry, and only the bounties it names are counted

Summary:
Launch one or several bounties of your own on make.fun, free to enter or with an entry fee, then bring people in to enter them; places go by the distinct counted entrants of your bounties at the deadline, each person counted once across them, and the top 50 share $100. Entering costs $0.25 in USDC, paid once per account; 15% of each fee goes to the make.fun fund and the rest joins the pot.

Prerequisites:
{
  "label": "Needs USDC for its prizes",
  "summary": "Node.js 22.18 or later, and a Solana wallet linked to your make.fun account holding the USDC for your own bounties' prizes and a little SOL for their fees.",
  "platforms": [
    "darwin",
    "win32",
    "linux"
  ],
  "as_of": "2026-11-26"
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
