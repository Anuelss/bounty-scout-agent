# BOUNTY SCOUT AGENT

Tell the agent your skills and available time; it reads the full corpus of
public bounty program briefs/rules in **one long-context request** and
replies with a ranked shortlist: clear reward, no entry fee, fresh program,
concrete first step.

Built for **MERRY SHIPMAS** (Fetch.ai challenge) with the long-context core
powered by **SubQ Savant** (4M-token context) for the SubQ Contextmaxxing
competition, Agent Workflow category.

## How it works

1. **Corpus** (`scout/corpus.py`) — collects public program briefs/rules
   into one structured document (index + every brief in full). Current
   corpus: 146 public bounty briefs (49 bug-bounty scope briefs + 97 make.fun bounties), ~413 KB.
2. **Ranking** (`scout/rank.py`) — one Savant request reads the entire
   corpus plus the user profile and returns a JSON shortlist with reward,
   fee, why-fit, first step, and risk per candidate. Facts come only from
   the corpus; unstated values are reported as "unknown". A deterministic
   heuristic ranker is the offline fallback.
3. **Snap gate** (`scout/snap_gate.py`, optional) — fast go/no-go decision
   per top candidate via SubQ Snap's structured-decision endpoint.
4. **Agent** (`agent.py`) — Fetch.ai uAgent scaffold speaking the Agent
   Chat Protocol (0.3.0): chat request → profile parse → ranking → reply.
   Hosting (Agentverse hosted vs mailbox) is decided once the official
   Fetch.ai brief is confirmed; no registration is baked in yet.

## Run

```bash
python3 cli.py build-corpus   # data/corpus.md + index + stats (corpus.md is gitignored; regenerate from your own briefs)
python3 cli.py rank           # one Savant request -> data/shortlist.json
python3 cli.py rank --heuristic
python3 cli.py gate           # Snap go/no-go on top 3
python3 cli.py demo           # offline chat-handler demo
python3 -m pytest tests/ -q
pip install uagents && AGENT_SEED=<your-own-seed> python3 agent.py
```

Set `SUBQ_API_KEY` in the environment for Savant/Snap calls; no API key
is stored in this repo. Set `AGENT_SEED` to your own seed before running
the uAgent, and never commit a real seed or key.

![Demo: ranked shortlist with Snap gate](demo.png)

## Status (14 Dec 2026)

Core built 13 Dec 2026; corpus enlarged and re-run 14 Dec 2026: 146
programs (412,923 chars); one real Savant request over the full corpus
(123,691 prompt tokens, 90s) returning an 8-program shortlist; Snap gate
"go" on the top 3; uAgent builds against the official AgentChatProtocol
0.3.0 models (uagents 0.26.1); pytest 5/5. Details in
`data/run-2026-12-14.md`; demo screenshot in `demo.png`. Remaining:
Fetch.ai brief/hosting decision, Agentverse registration, Shipmas
submit (due 20 Dec 14:59 WIB).

## Sample ranked bounty (no login needed)

Input: `skills: python, research, web security; 10 hours/week` →
1. Across Protocol (score 33.0; factors: skill match +20, no fee +8,
reward +5), 2. Kamino (23.0), 3. Pyth Network (18.5). Each reply shows
claim status, deadline, score, and top scoring factors; unstated values
are labelled unknown. Full sample in `AGENTVERSE_README.md`.
