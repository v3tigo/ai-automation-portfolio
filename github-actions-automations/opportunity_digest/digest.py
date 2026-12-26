"""Business Ops Automation: Daily RSS & Lead Opportunity Scorer + Digest."""

from __future__ import annotations

import argparse
import json
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any, Dict, List

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from common.llm_client import call_llm
from common.security import sanitize_untrusted_input

DEFAULT_KEYWORDS = {
    "automation": 25,
    "github actions": 25,
    "ai": 20,
    "healthcare": 20,
    "python": 15,
    "workflow": 15,
    "api": 10,
    "webhook": 10,
}


def parse_rss_xml(xml_text: str) -> List[Dict[str, str]]:
    root = ET.fromstring(xml_text)
    items: List[Dict[str, str]] = []
    for item in root.findall(".//item"):
        title = (item.findtext("title") or "").strip()
        link = (item.findtext("link") or "").strip()
        desc = (item.findtext("description") or "").strip()
        guid = (item.findtext("guid") or link or title).strip()
        items.append({"id": guid, "title": title, "link": link, "description": desc})
    return items


def score_opportunity(item: Dict[str, str], keywords: Dict[str, int] | None = None) -> Dict[str, Any]:
    rubric = keywords or DEFAULT_KEYWORDS
    safe_title, _ = sanitize_untrusted_input(item.get("title", ""), max_chars=300)
    safe_desc, _ = sanitize_untrusted_input(item.get("description", ""), max_chars=1500)
    text = f"{safe_title} {safe_desc}".lower()

    matched = [kw for kw in rubric if kw in text]
    raw_score = sum(rubric[kw] for kw in matched)
    score = min(100, raw_score)
    tier = "HIGH_FIT" if score >= 50 else ("MEDIUM_FIT" if score >= 25 else "LOW_FIT")

    return {
        "id": item.get("id", ""),
        "title": safe_title,
        "link": item.get("link", ""),
        "score": score,
        "tier": tier,
        "matched_keywords": matched,
    }


def generate_digest(xml_text: str, min_score: int = 25, seen_ids: set[str] | None = None) -> Dict[str, Any]:
    seen = seen_ids or set()
    raw_items = parse_rss_xml(xml_text)
    fresh_items = [it for it in raw_items if it["id"] not in seen]
    scored = [score_opportunity(it) for it in fresh_items]
    qualified = sorted(
        [s for s in scored if s["score"] >= min_score],
        key=lambda x: x["score"],
        reverse=True,
    )

    llm_resp = call_llm(
        system_prompt="Summarize the top 3 qualified opportunities in 1 concise line each.",
        user_prompt=json.dumps(qualified[:5]),
    )

    return {
        "total_fetched": len(raw_items),
        "new_unseen": len(fresh_items),
        "qualified_count": len(qualified),
        "min_score": min_score,
        "llm_provider": llm_resp.provider,
        "opportunities": qualified,
        "ai_highlight": llm_resp.content if not llm_resp.used_fallback else (
            f"Top match: {qualified[0]['title']} (Score {qualified[0]['score']}/100)"
            if qualified
            else "No opportunities met the minimum score threshold."
        ),
    }


def render_markdown(result: Dict[str, Any]) -> str:
    rows = "\n".join(
        f"| {o['score']} | `{o['tier']}` | [{o['title']}]({o['link']}) | {', '.join(o['matched_keywords'])} |"
        for o in result["opportunities"]
    )
    if not rows:
        rows = "| - | - | No qualified opportunities | - |"
    return (
        f"## Daily Opportunity & Lead Digest\n\n"
        f"- **Fetched:** {result['total_fetched']} | **New:** {result['new_unseen']} | **Qualified (≥{result['min_score']}):** {result['qualified_count']}\n"
        f"- **Highlight:** {result['ai_highlight']}\n\n"
        f"| Score | Tier | Opportunity | Matched Signals |\n"
        f"| --- | --- | --- | --- |\n"
        f"{rows}\n"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Daily RSS & Lead Opportunity Digest")
    parser.add_argument("--feed-file", help="Path to local RSS XML file")
    parser.add_argument("--feed-url", help="Remote RSS feed URL")
    parser.add_argument("--min-score", type=int, default=25, help="Minimum score (0-100)")
    parser.add_argument("--output-json", help="Optional path to write JSON output")
    parser.add_argument("--output-md", help="Optional path to write Markdown output")
    args = parser.parse_args()

    if args.feed_file:
        xml_text = Path(args.feed_file).read_text(encoding="utf-8")
    elif args.feed_url:
        with urllib.request.urlopen(args.feed_url, timeout=15) as resp:
            xml_text = resp.read().decode("utf-8")
    else:
        raise SystemExit("Provide either --feed-file or --feed-url")

    result = generate_digest(xml_text, min_score=args.min_score)
    md = render_markdown(result)

    if args.output_json:
        Path(args.output_json).write_text(json.dumps(result, indent=2), encoding="utf-8")
    if args.output_md:
        Path(args.output_md).write_text(md, encoding="utf-8")

    print(md)


if __name__ == "__main__":
    main()
