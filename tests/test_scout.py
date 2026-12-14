"""Offline tests: corpus, prompt, parsing, heuristic, chat handler."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from scout.corpus import collect, render_corpus  # noqa: E402
from scout.rank import (DEFAULT_PROFILE, build_prompt, parse_shortlist,  # noqa: E402
                        rank_heuristic)
from agent import format_shortlist, parse_profile  # noqa: E402


def _fixture(tmp_path):
    a = tmp_path / "alpha"
    a.mkdir()
    (a / "scope.md").write_text(
        "# Alpha Bounty\nReward up to $5,000 USDC. No entry fee. "
        "Safe harbor. Research and testing welcome.", encoding="utf-8")
    b = tmp_path / "beta"
    b.mkdir()
    (b / "scope.md").write_text(
        "# Beta Bounty\nReward 100 points. Entry fee $10 deposit required.",
        encoding="utf-8")
    return collect([a / "scope.md", b / "scope.md"])


def test_corpus_collect_and_render(tmp_path):
    programs = _fixture(tmp_path)
    assert [p.slug for p in programs] == ["alpha", "beta"]
    assert programs[0].fee_signal == "no_fee"
    assert programs[1].fee_signal == "fee"
    corpus = render_corpus(programs)
    assert "## PROGRAM alpha" in corpus and "## Index" in corpus


def test_prompt_contains_whole_corpus(tmp_path):
    corpus = render_corpus(_fixture(tmp_path))
    prompt = build_prompt(corpus, DEFAULT_PROFILE, 2)
    assert corpus in prompt and "ONLY a JSON array" in prompt


def test_parse_shortlist_tolerates_fences():
    items = parse_shortlist('```json\n[{"program": "alpha"}]\n```')
    assert items == [{"program": "alpha"}]


def test_heuristic_excludes_fee_programs(tmp_path):
    result = rank_heuristic(_fixture(tmp_path), DEFAULT_PROFILE)
    slugs = [i["program"] for i in result["shortlist"]]
    assert slugs == ["alpha"]


def test_parse_profile_and_format():
    profile = parse_profile("skills: python, research; 6 hours/week")
    assert profile["skills"] == ["python", "research"]
    assert profile["hours_per_week"] == 6
    text = format_shortlist({"engine": "test", "shortlist": [{
        "title": "Alpha", "program": "alpha", "reward": "$5,000",
        "fee": "none stated", "why_fit": "fits", "first_step": "read scope",
        "risk": "crowded"}]})
    assert "Alpha" in text and "First step: read scope" in text
