"""Ranking module: one Savant request reads the whole corpus + user
profile and returns a ranked shortlist. A deterministic heuristic ranker
is the offline fallback so the agent still answers if the API is down.
"""
from __future__ import annotations

import json
import re

from .corpus import Program
from .subq_client import savant_chat

DEFAULT_PROFILE = {
    "skills": ["research", "technical writing", "testing", "data analysis",
               "python", "web3 / smart-contract review"],
    "hours_per_week": 10,
    "constraints": [
        "no entry fee, no deposit, no paid tier",
        "no KYC before starting",
        "clear cash or USDC reward, not points/voucher only",
        "fresh or uncrowded program preferred",
        "first step must be doable today without an account in my name "
        "being created by someone else",
    ],
}

PROMPT_TEMPLATE = """You are Bounty Scout. Below is the FULL corpus of {n} bounty \
programs (briefs and rules) and a user profile. Read the entire corpus in \
this one request and rank the best programs for this user.

Rules:
- Use ONLY facts stated in the corpus. If reward/fee/deadline is not stated, \
write "unknown" — never invent numbers.
- Exclude programs that clearly require an entry fee, deposit, or paid tier.
- Prefer clear cash/USDC rewards, fresh/uncrowded programs, and a concrete \
first step the user can take today.
- Return ONLY a JSON array of at most {top} objects, no prose, each with keys:
  "program" (slug), "title", "reward" (as stated or "unknown"),
  "fee" ("none stated" | "fee" | "unknown"), "why_fit" (1-2 sentences),
  "first_step" (one concrete action), "risk" (main catch, 1 sentence).

USER PROFILE:
{profile}

CORPUS:
{corpus}
"""


def build_prompt(corpus: str, profile: dict, n_programs: int, top: int = 8) -> str:
    return PROMPT_TEMPLATE.format(
        n=n_programs, top=top,
        profile=json.dumps(profile, indent=2), corpus=corpus)


def parse_shortlist(text: str) -> list[dict]:
    """Extract the JSON array from a model reply (tolerates code fences)."""
    cleaned = re.sub(r"```(?:json)?", "", text).strip()
    start, end = cleaned.find("["), cleaned.rfind("]")
    if start == -1 or end <= start:
        raise ValueError("no JSON array in model reply")
    items = json.loads(cleaned[start:end + 1])
    if not isinstance(items, list) or not all(isinstance(i, dict) for i in items):
        raise ValueError("shortlist is not a list of objects")
    return items


def rank_with_savant(corpus: str, profile: dict, n_programs: int,
                     top: int = 8) -> dict:
    prompt = build_prompt(corpus, profile, n_programs, top)
    result = savant_chat(prompt, max_tokens=8192)
    if not result["text"]:
        raise RuntimeError(
            f"empty Savant reply (finish={result.get('finish_reason')}, "
            f"keys={result.get('message_keys')}, usage={result['usage']})")
    return {
        "engine": result["model"],
        "usage": result["usage"],
        "finish_reason": result.get("finish_reason"),
        "prompt_chars": len(prompt),
        "shortlist": parse_shortlist(result["text"]),
    }


# --- offline fallback -------------------------------------------------------

def _score(program: Program, profile: dict) -> float:
    text = program.text.lower()
    score = 0.0
    if program.fee_signal == "fee":
        score -= 50
    if program.fee_signal == "no_fee":
        score += 10
    if program.rewards_mentioned:
        score += 15
    if "usdc" in text:
        score += 10
    if "safe harbor" in text or "safe-harbor" in text:
        score += 8
    for skill in profile.get("skills", []):
        if skill.split()[0].lower() in text:
            score += 2
    if "kyc" in text:
        score -= 6
    if "points" in text and "usdc" not in text:
        score -= 6
    return score


def rank_heuristic(programs: list[Program], profile: dict, top: int = 8) -> dict:
    ranked = sorted(programs, key=lambda p: _score(p, profile), reverse=True)
    shortlist = [{
        "program": p.slug,
        "title": p.title,
        "reward": ", ".join(p.rewards_mentioned) or "unknown",
        "fee": p.fee_signal,
        "why_fit": "Heuristic fallback score "
                   f"{_score(p, profile):.0f} (reward/fee/skill signals).",
        "first_step": "Re-read the official program page and confirm scope.",
        "risk": "Fallback ranking — verify reward and fee on the official page.",
    } for p in ranked[:top] if p.fee_signal != "fee"]
    return {"engine": "heuristic-fallback", "usage": {}, "shortlist": shortlist}
