# Bounty Scout Agent — find paid bounties that fit your skills

Tell Bounty Scout your skills and how much time you have. It searches an
index distilled from **146 public bounty briefs** (bug-bounty programs +
make.fun bounties) and replies in chat with a ranked shortlist: reward,
entry fee, why it fits you, a concrete first step, and the main risk.

No entry-fee programs. Anything a brief doesn't state is shown as
"unknown" — never invented. Always verify live terms on the official
program page before starting.

## Try it

> skills: python, research, web security; 10 hours/week — find me a
> bounty with a clear reward and no entry fee

> I write and do design, 5 hours — quick wins please

Different skills/hours give a different ranking: low time budgets favour
one-line/quick tasks, security skills surface bug-bounty programs.

## How it works

1. Corpus of 146 public briefs collected and indexed (Dec 2026).
2. Full-corpus ranking in one long-context request (SubQ Savant,
   123,691 prompt tokens on the verified 14 Dec run) + a fast go/no-go
   gate on the top 3 — see the repo.
3. This hosted agent answers instantly from the embedded fee-free index
   (85 programs) so the chat never waits on an external API.

Repo + demo: https://github.com/Anuelss/bounty-scout-agent

Tags: bounty, bug bounty, jobs, earn, web3, research, make.fun, scout

## Sample ranked bounty (no login needed)

Input: `skills: python, research, web security; 10 hours/week`

1. **Across Protocol — Bug Bounty Scope** — Reward $1,000–$1,000,000, fee none stated, score 33.0. Claim status: unknown (verify official page). Deadline: unknown (verify official page). Top scoring factors: skill match research+security (+20); no entry fee (+8); reward size (+5).
2. **Kamino — Bug Bounty Scope** — Reward up to $1.5M, fee none stated, score 23.0. Claim status/deadline: unknown, verify. Factors: security match (+10); no fee (+8); reward (+5).
3. **Pyth Network — Bug Bounty Scope** — Reward $1,000–$10,000, fee none stated, score 18.5. Claim status/deadline: unknown, verify. Factors: security match (+10); no fee (+8); reward (+0.5).

Every chat reply now shows claim status, deadline, score, and top
scoring factors per bounty. Unknown values are labelled unknown, never
invented — always verify live terms before starting.
