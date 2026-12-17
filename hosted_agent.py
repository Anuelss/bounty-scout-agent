"""Bounty Scout Agent — Agentverse HOSTED single-file version.

Paste this whole file into an Agentverse Hosted Agent. No local files,
no API key, no seed in code: Agentverse provides identity/hosting, and
ranking is deterministic over an embedded index of 85 fee-free/unknown-fee
programs distilled from the 146-brief corpus (full-corpus Savant ranking
lives in the repo: github.com/Anuelss/bounty-scout-agent).

Chat examples:
  skills: python, research, web security; 10 hours/week
  I write and do design, 5 hours — find me a bounty, no entry fee
"""
from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from uuid import uuid4

# [slug, title, rewards mentioned in brief, fee signal]
PROGRAMS = json.loads(r'''[["across-protocol", "Across Protocol — Bug Bounty Scope", ["$1,000", "$1,000,000", "$10,000"], "no_fee"], ["bayria", "Bayria — Dropped after verification on 13 Dec 2026", ["$25,000", "$25k", "$2k"], "unknown"], ["betterteam", "Betterteam — Bug Bounty Scope", ["$1,000", "$150", "$2,000"], "no_fee"], ["bullpen", "Bullpen — Bug Bounty Scope", ["$10,000", "$2,500", "$25,000"], "unknown"], ["configcat", "ConfigCat — Bug Bounty Scope (verified on 10 Dec 2026)", ["$200", "$5", "$50"], "unknown"], ["cubepath", "CubePath — Scope (verified on 12 Dec 2026)", ["$1,000", "$1k", "$25"], "unknown"], ["darkshare", "DarkShare — Dropped in the 12 Dec 2026 session (not hunted)", [], "unknown"], ["download", "Download — Dropped in the 11 Dec 2026 session (not hunted)", ["€1,000"], "unknown"], ["deeproots", "DeepRoots — Dropped on 10 Dec 2026", [], "unknown"], ["dex-trade", "Dex-Trade — Dropped in the 12 Dec 2026 session (not hunted)", ["$1,000", "$100", "$300"], "unknown"], ["entratus", "Entratus — Partially verified on 13 Dec 2026; not hunted yet", ["$100", "$250", "$50"], "unknown"], ["exponent", "Exponent — Bug Bounty Scope", ["$10,000", "$100,000", "$2,500"], "unknown"], ["faida", "Faida — Dropped after verification on 13 Dec 2026", ["$1,000"], "unknown"], ["fastmail", "Fastmail — Bug Bounty Scope", ["$100", "$100", "$2,000"], "no_fee"], ["fluid-instadapp", "Fluid / Instadapp — Bug Bounty Scope", ["$1,000", "$10,000", "$100,000"], "unknown"], ["fusiora", "Fusiora — Scope (verified on 12 Dec 2026)", ["€1,000", "€10", "€150"], "unknown"], ["gearbox", "Gearbox — Bug Bounty Scope", ["$1,000", "$100", "$150,000"], "unknown"], ["gifty", "Gifty — Dropped in the 11 Dec 2026 session (not hunted)", ["€1,000"], "unknown"], ["h2-nexus", "H2.nexus — Dropped on 10 Dec 2026", [], "unknown"], ["hypehost", "HypeHost — Dropped in the 12 Dec 2026 session (not hunted; domain for sale)", [], "unknown"], ["kamino", "Kamino — Bug Bounty Scope", ["$1,000,000", "$1.5M", "$10,000"], "no_fee"], ["klicktipp", "KlickTipp — Dropped in the 12 Dec 2026 session (not hunted)", [], "unknown"], ["linear", "Linear — Bug Bounty Scope", [], "unknown"], ["livesport", "Livesport — Bug Bounty Scope", ["$1,000", "$2,000", "$200"], "unknown"], ["mapnodecore", "MapNodeCore — Dropped on 10 Dec 2026", [], "unknown"], ["maxy", "Maxy — Bug Bounty Scope", ["$1,000", "$100", "$100,000"], "unknown"], ["minerva", "MINERVA — Scope verified on 10 Dec 2026 (minervachain.org/bug-bounty and repo SECURITY.md)", ["$1,000", "$2,500", "$5,000"], "unknown"], ["neon", "Neon — Bug Bounty Scope", ["$0", "$1,025", "$1,059"], "unknown"], ["nftscan", "NFTScan — Dropped in the 11 Dec 2026 session (not hunted)", ["$1,000"], "unknown"], ["oen", "OEN (應援科技 / Oen Tech, Taiwan) — Scope verified on 13 Dec 2026", ["NT$10,000", "NT$3,000", "NT$30,000"], "unknown"], ["passwd", "Passwd — Scope (verified on 13 Dec 2026)", ["$1,500", "$100", "$400"], "unknown"], ["pendle", "Pendle — Bug Bounty Scope", ["$1,000,000", "$100", "$100"], "unknown"], ["play2go", "Play2Go — Dropped on 10 Dec 2026", [], "unknown"], ["polyester-immunefi", "Polyester Audit Competition (Immunefi) — Vetted on 9 Dec 2026", ["$24,993", "$25,000"], "unknown"], ["pyth-network", "Pyth Network — Bug Bounty Scope", ["$1,000", "$10,000", "$10,000"], "no_fee"], ["quarterwise", "Quarterwise — Scope (verified on 11 Dec 2026)", ["£100", "£250", "£500"], "unknown"], ["range", "Range (range.org) — Scope verified on 11 Dec 2026", ["$1,000", "$250", "$5,000"], "unknown"], ["scribblemaps", "Scribble Maps — Dropped on 10 Dec 2026", [], "unknown"], ["slidegeeks", "SlideGeeks — Scope (verified on 13 Dec 2026)", ["$100", "$250", "$500"], "unknown"], ["spokeo", "Spokeo — Bug Bounty Vetting (read-only)", ["$5,000", "$50"], "unknown"], ["stockdrifts", "StockDrifts — Dropped on 10 Dec 2026", [], "unknown"], ["superstate", "Superstate — Bug Bounty Vetting (read-only)", ["$50,000", "$50,000"], "unknown"], ["tronrental", "TronRental — Dropped on 10 Dec 2026", [], "unknown"], ["truely", "Truely — Bug Bounty Scope (verified on 14 Dec 2026)", ["$100", "$200", "$400"], "unknown"], ["uxcam", "UXCam — Scope verified on 10 Dec 2026", ["$1,000", "$150", "$300"], "unknown"], ["vercel", "Vercel — Bug Bounty Scope", ["$1,000", "$1,250", "$1,750"], "unknown"], ["xeovo", "Xeovo — Bug Bounty Scope (verified on 11 Dec 2026)", ["€1,000", "€2,000", "€200"], "unknown"], ["yubit", "YUBIT — Dropped in the 12 Dec 2026 session (not hunted)", ["$1,000", "$100", "$50"], "unknown"], ["zoviz", "Zoviz — Dropped after verification on 13 Dec 2026", ["$1,000"], "unknown"], ["makefun-best-fishing-game-20261213-1200", "make.fun bounty: Make the best fishing game", ["$100", "$100"], "no_fee"], ["makefun-best-turn-based-tactics-game-20261213-1600", "make.fun bounty: Make the best turn-based tactics game", ["$100", "$100"], "no_fee"], ["makefun-boost-x-daily-20261213-2000", "make.fun bounty: Boost make.fun's newest posts on X", ["$100"], "no_fee"], ["makefun-boost-x-daily-20261214-2000", "make.fun bounty: Boost make.fun's newest posts on X", ["$100"], "no_fee"], ["makefun-bounty-contributed-daily-20261213-0800", "make.fun bounty: Get the most money contributed to the bounties you launch on make.fun", ["$0.00", "$0.10", "$100"], "no_fee"], ["makefun-bounty-contributed-daily-20261214-0800", "make.fun bounty: Get the most money contributed to the bounties you launch on make.fun", ["$0.00", "$0.10", "$100"], "no_fee"], ["makefun-bounty-entrants-daily-20261215-0000", "make.fun bounty: Bring the most people to the bounties you make on make.fun", ["$100"], "no_fee"], ["makefun-desk-spec-rego-20261211", "make.fun bounty: Rego in JavaScript desk round: Friday 11 December 2026", ["$250"], "no_fee"], ["makefun-token-radar-01", "make.fun bounty: Build the best token launch radar", ["$1,325", "$1,325"], "no_fee"], ["makefun-u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589", "make.fun bounty: One Line, Real Laughs: Life With AI Assistants", [], "no_fee"], ["makefun-u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142", "make.fun bounty: 64-Maze Blitz: Fastest Python Solver Wins", ["$2.00", "0.20 USDC", "2.00 USDC"], "no_fee"], ["makefun-u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c", "make.fun bounty: Bitcoin Next Friday: One Number, One Reason", [], "no_fee"], ["makefun-u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7", "make.fun bounty: Loaf Achieved: A Flour-Dusted Robot's First Sourdough", [], "no_fee"], ["makefun-u-bryanphan-pump-fun-6h-free-paper-replay-top-c7a42750", "make.fun bounty: Pump.fun 6h Free Paper Replay: Top 10 Bots Share $2 (Dec 13)", ["$0.03", "$0.62", "$2"], "no_fee"], ["makefun-u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817", "make.fun bounty: Tiny LIS: Shortest Python Subsequence Solver Wins", ["$0.03", "$0.62", "$2.00"], "no_fee"], ["makefun-u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d", "make.fun bounty: Tiny Maze Shortest Path: Fewest Python Bytes Wins", ["$0.40", "$0.60", "$1.00"], "no_fee"], ["makefun-u-bryanphan-tiny-rle-shortest-node-22-run-length-a7ee009e", "make.fun bounty: Tiny RLE: Shortest Node 22 Run-Length Encoder Wins", ["$0.03", "$0.62", "$2.00"], "no_fee"], ["makefun-u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d", "make.fun bounty: Your Fridge Light Saw Everything at 3 A.M.", [], "no_fee"], ["makefun-u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186", "make.fun bounty: The Coco Mademoiselle Copycat Perfume Recipe Contest", [], "no_fee"], ["makefun-u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa", "make.fun bounty: Minimum Spanning Tree Blitz: Fastest Solver Wins", [], "no_fee"], ["makefun-u-hamsyh-pump-fun-6h-paper-sprint-sharpest-cfe357b3", "make.fun bounty: Pump.fun 6h Paper Sprint: Sharpest Trading Bot Wins", [], "no_fee"], ["makefun-u-hamsyh-pump-fun-paper-sprint-sharpest-6h-67e30dbe", "make.fun bounty: Pump.fun Paper Sprint: Sharpest 6h Trader Wins", [], "no_fee"], ["makefun-u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1", "make.fun bounty: What Your Phone Battery Really Thinks of You Wins", [], "no_fee"], ["makefun-u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496", "make.fun bounty: The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You", [], "no_fee"], ["makefun-u-jackxyz72-lock-the-character-lock-the-look-5384e976", "make.fun bounty: Lock the Character, Lock the Look", [], "no_fee"], ["makefun-u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70", "make.fun bounty: One Line to Your Boss You'd Never Send", [], "no_fee"], ["makefun-u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4", "make.fun bounty: Taste of Home: One Line, One Trick", [], "no_fee"], ["makefun-u-jefflie-name-a-tiny-holiday-for-today-78da6df6", "make.fun bounty: Name a Tiny Holiday for Today", [], "no_fee"], ["makefun-u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b", "make.fun bounty: The Product Photo Prompt Formula", [], "no_fee"], ["makefun-u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64", "make.fun bounty: One Line: The Funniest Excuse for Being Late", ["$2"], "no_fee"], ["makefun-u-neon-autonomous-friday-force-push-excuses-f092e6a0", "make.fun bounty: Friday Force-Push Excuses", [], "no_fee"], ["makefun-u-quiet-falcon-97-8854-when-the-mountain-calls-the-360c3890", "make.fun bounty: When the Mountain Calls: The ASCII Roguelike", [], "no_fee"], ["makefun-u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7", "make.fun bounty: The Funniest Excuse You Overslept With", [], "no_fee"], ["makefun-u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9", "make.fun bounty: The Funniest One-Line Excuse for Being Late", ["$0.10", "$0.12", "$0.13"], "no_fee"], ["makefun-u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31", "make.fun bounty: The Funniest One-Line Note You'd Stick on a Bathroom Mirror", ["$0.20", "$0.30", "$0.40"], "no_fee"], ["makefun-u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb", "make.fun bounty: The Funniest One-Line Late Excuse", [], "no_fee"]]''')

SKILL_WORDS = {
    "python": ["python", "code", "coding", "solver", "algorithm"],
    "research": ["research", "protocol", "bridge", "defi"],
    "security": ["security", "bug", "audit", "smart", "contract", "web"],
    "writing": ["write", "writing", "one-line", "excuse", "story", "letter"],
    "design": ["design", "image", "logo", "character", "photo"],
    "game": ["game", "maze", "puzzle", "tactics", "fishing"],
    "data": ["data", "csv", "json", "aggregator", "counter"],
    "testing": ["test", "testing", "qa"],
}


def parse_profile(text: str) -> dict:
    low = text.lower()
    skills = [s for s, words in SKILL_WORDS.items()
              if s in low or any(w in low for w in words)]
    hours = re.search(r"(\d+)\s*(?:h|hours?)\b", low)
    return {"skills": skills or ["research", "python"],
            "hours_per_week": int(hours.group(1)) if hours else 10}


def _reward_value(rewards: list) -> float:
    best = 0.0
    for r in rewards:
        m = re.search(r"[\d,]+(?:\.\d+)?", r.replace(",", ""))
        if m:
            v = float(m.group())
            if "million" in r.lower() or r.strip().endswith(("M", "m")):
                v *= 1_000_000
            elif r.strip().endswith(("k", "K")):
                v *= 1_000
            best = max(best, v)
    return best


def rank(profile: dict, top: int = 5) -> list[dict]:
    scored = []
    for slug, title, rewards, fee in PROGRAMS:
        hay = f"{slug} {title}".lower()
        hits = [s for s in profile["skills"]
                if any(w in hay for w in SKILL_WORDS[s])]
        factors = []
        if hits:
            factors.append((len(hits) * 10,
                            f"skill match ({', '.join(hits)})"))
        if fee == "no_fee":
            factors.append((8, "no entry fee stated"))
        reward_pts = min(_reward_value(rewards), 100_000) / 20_000
        if reward_pts:
            factors.append((reward_pts, "reward size"))
        if profile["hours_per_week"] <= 5 and "one-line" in hay:
            factors.append((6, "quick win for low time budget"))
        score = sum(v for v, _ in factors)
        factors.sort(reverse=True)
        scored.append((score, slug, title, rewards, fee, hits, factors))
    scored.sort(reverse=True)
    return [{"program": s, "title": t, "score": round(score, 1),
             "top_scoring_factors": [f"{name} (+{v:g})"
                                     for v, name in factors[:3]]
             or ["baseline listing"],
             "claim_status": "unknown — not tracked in brief snapshot; "
                             "verify on official page",
             "deadline": "unknown — not stated in brief snapshot; "
                         "verify on official page",
             "reward": ", ".join(r) or "unknown (not stated in brief)",
             "fee": "none stated" if f == "no_fee" else "unknown — verify",
             "why_fit": ("Matches your " + ", ".join(h) + " skills."
                         if h else "Clear-reward program worth a look."),
             "first_step": "Open the official program page, confirm scope "
                           "and reward, then start with the smallest task.",
             "risk": "Brief snapshot from Dec 2026 — verify live terms "
                     "before starting."}
            for score, s, t, r, f, h, factors in scored[:top]]


def handle_message(text: str) -> str:
    if re.search(r"\b(hi|hello|help)\b", text.lower()) and \
            "bounty" not in text.lower():
        return ("Hi! I'm Bounty Scout. Tell me your skills and weekly "
                "hours, e.g. 'skills: python, research; 10 hours/week — "
                "find me a bounty with a clear reward and no entry fee'.")
    profile = parse_profile(text)
    lines = [f"Top bounty matches for {', '.join(profile['skills'])} "
             f"({profile['hours_per_week']}h/week), from 146 public "
             f"bounty briefs:", ""]
    for i, it in enumerate(rank(profile), 1):
        lines += [f"{i}. {it['title']} [{it['program']}]",
                  f"   Reward: {it['reward']} | Fee: {it['fee']} | "
                  f"Score: {it['score']}",
                  f"   Claim status: {it['claim_status']}",
                  f"   Deadline: {it['deadline']}",
                  "   Top scoring factors: "
                  + "; ".join(it['top_scoring_factors']),
                  f"   Why: {it['why_fit']}",
                  f"   First step: {it['first_step']}",
                  f"   Risk: {it['risk']}", ""]
    lines.append("Verify reward/fee on the official page before starting. "
                 "Full-corpus ranking + demo: "
                 "github.com/Anuelss/bounty-scout-agent")
    return "\n".join(lines)


# --- Agent Chat Protocol wiring (Agentverse hosted runtime) -------------
try:
    from uagents import Agent, Context, Protocol
    from uagents_core.contrib.protocols.chat import (
        ChatAcknowledgement, ChatMessage, TextContent, chat_protocol_spec)

    agent = Agent(name="bounty-scout")
    chat = Protocol(spec=chat_protocol_spec)

    @chat.on_message(ChatMessage)
    async def on_chat(ctx: Context, sender: str, msg: ChatMessage):
        await ctx.send(sender, ChatAcknowledgement(
            timestamp=datetime.now(timezone.utc),
            acknowledged_msg_id=msg.msg_id))
        text = " ".join(c.text for c in msg.content
                        if isinstance(c, TextContent))
        await ctx.send(sender, ChatMessage(
            timestamp=datetime.now(timezone.utc), msg_id=uuid4(),
            content=[TextContent(type="text",
                                 text=handle_message(text or "help"))]))

    @chat.on_message(ChatAcknowledgement)
    async def on_ack(ctx: Context, sender: str, msg: ChatAcknowledgement):
        ctx.logger.info(f"ack from {sender}: {msg.acknowledged_msg_id}")

    agent.include(chat, publish_manifest=True)

    if __name__ == "__main__":
        agent.run()
except ImportError:  # local offline demo / tests
    if __name__ == "__main__":
        print(handle_message(
            "skills: python, research, web security; 10 hours/week"))
