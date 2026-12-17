"""Hosted single-file agent: profile parse, ranking, reply shape."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from hosted_agent import PROGRAMS, handle_message, parse_profile, rank  # noqa: E402


def test_embedded_index_has_no_fee_programs():
    assert len(PROGRAMS) >= 80
    assert all(fee != "fee" for *_x, fee in PROGRAMS)


def test_profile_parse():
    p = parse_profile("skills: python, design; 6 hours")
    assert "python" in p["skills"] and p["hours_per_week"] == 6


def test_ranking_changes_with_profile():
    a = rank(parse_profile("python security 10 hours"))[0]["program"]
    b = rank(parse_profile("writing stories 3 hours"))[0]["program"]
    assert a != b


def test_reply_shape():
    out = handle_message("skills: research; 10 hours/week")
    for needle in ("Reward:", "Fee:", "Why:", "First step:", "Risk:",
                   "Verify reward/fee"):
        assert needle in out


def test_reply_shows_claim_deadline_factors():
    out = handle_message("skills: python, security; 10 hours/week")
    for needle in ("Claim status:", "Deadline:", "Score:",
                   "Top scoring factors:", "skill match"):
        assert needle in out
    item = rank(parse_profile("python security 10 hours"))[0]
    assert item["claim_status"].startswith("unknown")
    assert item["deadline"].startswith("unknown")
    assert item["top_scoring_factors"]
