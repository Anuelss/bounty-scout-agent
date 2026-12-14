"""Optional Snap gate: fast go/no-go per shortlisted candidate before the
user commits time. Uses Snap's structured-decision endpoint; failures are
reported as "skipped", never fatal.
"""
from __future__ import annotations

from .subq_client import snap_decide

QUESTIONS = {
    "verdict": {
        "type": "choice",
        "instructions": "Given the candidate summary, should the user start "
                        "this bounty today or skip it?",
        "criteria": {
            "go": "Clear reward, no entry fee/deposit, concrete first step",
            "no_go": "Fee/deposit/KYC upfront, unclear reward, or no first step",
        },
    },
    "fee_ok": {
        "type": "noul",
        "instructions": "Is this candidate free to start (no entry fee, "
                        "deposit, or paid tier)?",
        "criteria": {
            "true": "free to start",
            "false": "requires payment to start",
        },
    },
}


def gate_candidate(candidate: dict) -> dict:
    state = (
        f"Program: {candidate.get('title')} ({candidate.get('program')})\n"
        f"Reward: {candidate.get('reward')}\nFee: {candidate.get('fee')}\n"
        f"Why fit: {candidate.get('why_fit')}\n"
        f"First step: {candidate.get('first_step')}\n"
        f"Risk: {candidate.get('risk')}"
    )
    try:
        response = snap_decide(state, QUESTIONS)
    except Exception as exc:  # gate is optional; ranking already stands
        return {"program": candidate.get("program"), "verdict": "skipped",
                "error": type(exc).__name__}
    answers = response.get("answers", {})
    verdict = (answers.get("verdict") or {}).get("choice", "unknown")
    return {
        "program": candidate.get("program"),
        "verdict": verdict,
        "fee_ok": (answers.get("fee_ok") or {}).get("noul"),
        "answers": answers,
        "usage": response.get("usage", {}),
    }


def gate_shortlist(shortlist: list[dict], limit: int = 3) -> list[dict]:
    return [gate_candidate(c) for c in shortlist[:limit]]
