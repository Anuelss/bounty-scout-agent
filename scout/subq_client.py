"""Thin SubQ client (Savant chat + Snap structured decisions).

Set SUBQ_API_KEY in the environment to call https://api.subq.ai/v1
directly. No key is stored in this repo. (In the author's Muse
workspace, a registered connector helper is used as a fallback so the
key never appears in code or shell history.)
"""
from __future__ import annotations

import importlib.util
import json
import os
import sys
import urllib.request
from pathlib import Path

BASE = "https://api.subq.ai/v1"
HELPER = Path.home() / "workspace/custom-connectors/custom.subq/bin/subq.py"


def _call(path: str, body: dict, timeout: int = 900) -> dict:
    key = os.environ.get("SUBQ_API_KEY")
    if key:
        request = urllib.request.Request(
            BASE + path,
            data=json.dumps(body).encode("utf-8"),
            headers={"Authorization": f"Bearer {key}",
                     "Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return json.loads(response.read().decode("utf-8"))
    if HELPER.is_file():
        spec = importlib.util.spec_from_file_location("subq_helper", HELPER)
        module = importlib.util.module_from_spec(spec)
        sys.modules.setdefault("subq_helper", module)
        spec.loader.exec_module(module)
        return module.call("POST", path, body, timeout=timeout)
    raise RuntimeError("set SUBQ_API_KEY in the environment")


def savant_chat(prompt: str, model: str = "subq-savant-1.4",
                max_tokens: int = 4096) -> dict:
    """One long-context chat completion. Returns text + usage."""
    body = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": max_tokens,
    }
    response = _call("/chat/completions", body, timeout=900)
    choice = (response.get("choices") or [{}])[0]
    message = choice.get("message") or {}
    text = message.get("content") or ""
    return {"text": text, "usage": response.get("usage", {}), "model": model,
            "finish_reason": choice.get("finish_reason"),
            "message_keys": sorted(message.keys())}


def snap_decide(state: str, questions: dict, model: str = "subq-snap-1.3") -> dict:
    """Fast structured decision via POST /v1/systemone (Snap only)."""
    body = {"model": model, "state": state, "questions": questions}
    return _call("/systemone", body, timeout=120)
