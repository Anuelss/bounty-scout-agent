"""Corpus module: collect public bounty program briefs/rules into one
structured document sized for a single long-context Savant request.

Sources are local Markdown scope/brief files (verified against each
program's official page when written). Only scope/brief material goes in;
never findings, drafts, credentials, or private notes.
"""
from __future__ import annotations

import hashlib
import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path

REWARD_RE = re.compile(
    r"(?:USDC|USD|USDT|\$|€|£|NT\$)\s?[\d][\d,]*\.?\d*\s?(?:k|K|M|million)?(?![\w])"
    r"|[\d][\d,]*\.?\d*\s?(?:USDC|USD|USDT)\b",
)
FEE_HINTS = ("entry fee", "participation fee", "deposit required", "paid tier")
NO_FEE_HINTS = ("no entry fee", "free to enter", "tanpa entry fee", "gratis")


@dataclass
class Program:
    slug: str
    title: str
    source: str
    chars: int
    rewards_mentioned: list[str]
    fee_signal: str  # "fee" | "no_fee" | "unknown"
    text: str


def _title(text: str, slug: str) -> str:
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("#"):
            return line.lstrip("# ").strip() or slug
    return slug.replace("-", " ").title()


def _fee_signal(text: str) -> str:
    m = re.search(r"Entry fee USD:\s*(null|None|[\d.]+)", text)
    if m:
        return "no_fee" if m.group(1) in ("null", "None", "0", "0.0") else "fee"
    low = text.lower()
    if any(h in low for h in NO_FEE_HINTS):
        return "no_fee"
    if any(h in low for h in FEE_HINTS):
        return "fee"
    return "unknown"


def load_program(path: Path) -> Program:
    text = path.read_text(encoding="utf-8", errors="replace").strip()
    slug = path.parent.name if path.name == "scope.md" else path.stem
    rewards = sorted(set(REWARD_RE.findall(text)))[:12]
    return Program(
        slug=slug,
        title=_title(text, slug),
        source=str(path),
        chars=len(text),
        rewards_mentioned=rewards,
        fee_signal=_fee_signal(text),
        text=text,
    )


def collect(paths: list[Path]) -> list[Program]:
    """Load programs, dropping exact-duplicate briefs."""
    seen: set[str] = set()
    programs: list[Program] = []
    for path in sorted(paths):
        if not path.is_file():
            continue
        program = load_program(path)
        digest = hashlib.sha256(program.text.encode()).hexdigest()
        if digest in seen or not program.text:
            continue
        seen.add(digest)
        programs.append(program)
    return programs


def render_corpus(programs: list[Program]) -> str:
    """One structured document: index first, then every brief in full."""
    lines = [
        "# Bounty program corpus",
        f"Programs: {len(programs)}",
        "",
        "## Index",
    ]
    for p in programs:
        rewards = ", ".join(p.rewards_mentioned) or "not stated"
        lines.append(f"- {p.slug}: {p.title} | rewards: {rewards} | fee: {p.fee_signal}")
    lines.append("")
    for p in programs:
        lines += [
            f"## PROGRAM {p.slug}",
            f"Title: {p.title}",
            f"Fee signal: {p.fee_signal}",
            "",
            p.text,
            "",
            "---",
            "",
        ]
    return "\n".join(lines)


def corpus_stats(programs: list[Program], corpus: str) -> dict:
    return {
        "programs": len(programs),
        "corpus_chars": len(corpus),
        "approx_tokens": len(corpus) // 4,
        "fee_signals": {
            signal: sum(1 for p in programs if p.fee_signal == signal)
            for signal in ("fee", "no_fee", "unknown")
        },
        "slugs": [p.slug for p in programs],
    }


def build_corpus(source_globs: list[str], out_dir: Path) -> dict:
    paths: list[Path] = []
    for pattern in source_globs:
        paths.extend(Path("/").glob(pattern.lstrip("/")) if pattern.startswith("/")
                     else Path.cwd().glob(pattern))
    programs = collect(paths)
    corpus = render_corpus(programs)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "corpus.md").write_text(corpus, encoding="utf-8")
    index = [{k: v for k, v in asdict(p).items() if k != "text"} for p in programs]
    (out_dir / "corpus-index.json").write_text(
        json.dumps(index, indent=2, ensure_ascii=False), encoding="utf-8")
    stats = corpus_stats(programs, corpus)
    (out_dir / "corpus-stats.json").write_text(
        json.dumps(stats, indent=2), encoding="utf-8")
    return stats
