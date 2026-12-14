"""Bounty Scout Agent — Fetch.ai uAgent scaffold (Agent Chat Protocol).

Thin by design until the Fetch.ai brief/hosting decision lands:
chat request -> parse profile -> rank corpus (Savant, heuristic fallback)
-> reply shortlist. No Agentverse registration or mailbox yet.

Run locally (needs `pip install uagents`):
    python3 agent.py
Without uagents installed, `handle_message()` still works and is what the
tests exercise; the ACP wiring below activates only when uagents imports.
"""
from __future__ import annotations

import json
import os
import re
from pathlib import Path

from scout.corpus import collect, render_corpus
from scout.rank import DEFAULT_PROFILE, rank_heuristic, rank_with_savant

DATA = Path(__file__).parent / "data"
SOURCE_GLOBS = [str(Path.home() / "workspace/bugbounty/*/scope.md")]


def parse_profile(text: str) -> dict:
    """Extract skills/hours from a free-text chat message, else defaults."""
    profile = json.loads(json.dumps(DEFAULT_PROFILE))
    hours = re.search(r"(\d+)\s*(?:h|hours?|jam)\b", text, re.I)
    if hours:
        profile["hours_per_week"] = int(hours.group(1))
    skills = re.search(r"skills?\s*[:=]\s*([^\n.;]+)", text, re.I)
    if skills:
        profile["skills"] = [s.strip() for s in skills.group(1).split(",")
                              if s.strip()]
    return profile


def format_shortlist(result: dict) -> str:
    lines = [f"Top bounty matches (engine: {result['engine']}):", ""]
    for i, item in enumerate(result["shortlist"], 1):
        lines += [
            f"{i}. {item.get('title')} [{item.get('program')}]",
            f"   Reward: {item.get('reward')} | Fee: {item.get('fee')}",
            f"   Why: {item.get('why_fit')}",
            f"   First step: {item.get('first_step')}",
            f"   Risk: {item.get('risk')}",
            "",
        ]
    lines.append("Verify reward/fee on the official page before starting.")
    return "\n".join(lines)


def handle_message(text: str, use_savant: bool = True) -> str:
    """Core chat handler shared by ACP wiring and tests."""
    profile = parse_profile(text)
    corpus_file = DATA / "corpus.md"
    programs = collect([p for pattern in SOURCE_GLOBS
                        for p in Path("/").glob(pattern.lstrip("/"))])
    corpus = (corpus_file.read_text(encoding="utf-8")
              if corpus_file.is_file() else render_corpus(programs))
    if use_savant:
        try:
            result = rank_with_savant(corpus, profile, len(programs))
            return format_shortlist(result)
        except Exception:
            pass  # fall through to heuristic; agent must still answer
    return format_shortlist(rank_heuristic(programs, profile))


def build_agent():
    """uAgent + Agent Chat Protocol (0.3.0) wiring; import-guarded."""
    from datetime import datetime, timezone
    from uuid import uuid4

    from uagents import Agent, Context, Protocol
    from uagents_core.contrib.protocols.chat import (
        ChatAcknowledgement, ChatMessage, TextContent, chat_protocol_spec)

    seed = os.environ.get("AGENT_SEED")
    if not seed:
        raise RuntimeError("set AGENT_SEED to your own agent seed")
    agent = Agent(name="bounty-scout", seed=seed,
                  port=8001, endpoint=["http://127.0.0.1:8001/submit"])
    chat = Protocol(spec=chat_protocol_spec)

    @chat.on_message(ChatMessage)
    async def on_chat(ctx: Context, sender: str, msg: ChatMessage):
        await ctx.send(sender, ChatAcknowledgement(
            timestamp=datetime.now(timezone.utc),
            acknowledged_msg_id=msg.msg_id))
        text = " ".join(c.text for c in msg.content
                        if isinstance(c, TextContent))
        reply = handle_message(text or "find me a bounty")
        await ctx.send(sender, ChatMessage(
            timestamp=datetime.now(timezone.utc), msg_id=uuid4(),
            content=[TextContent(type="text", text=reply)]))

    @chat.on_message(ChatAcknowledgement)
    async def on_ack(ctx: Context, sender: str, msg: ChatAcknowledgement):
        ctx.logger.info(f"ack from {sender}: {msg.acknowledged_msg_id}")

    agent.include(chat, publish_manifest=True)
    return agent


if __name__ == "__main__":
    try:
        build_agent().run()
    except ImportError:
        print("uagents not installed — running one offline demo instead:\n")
        print(handle_message("skills: research, python; 10 hours/week",
                             use_savant=False))
