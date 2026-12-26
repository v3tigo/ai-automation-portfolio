"""Release & Client Reporting Automation: Technical & Stakeholder Release Notes."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from common.llm_client import call_llm
from common.security import sanitize_untrusted_input


def classify_commit(message: str) -> str:
    lower = message.lower().strip()
    if "breaking" in lower or "!:" in lower:
        return "Breaking Changes"
    if lower.startswith(("sec", "security")) or "cve" in lower or "redact" in lower:
        return "Security & Compliance"
    if lower.startswith(("feat", "add")):
        return "Features"
    if lower.startswith(("fix", "bug", "hotfix")):
        return "Bug Fixes"
    return "Maintenance & Docs"


def generate_release_notes(version: str, commits: List[Dict[str, str]]) -> Dict[str, Any]:
    grouped: Dict[str, List[str]] = {
        "Breaking Changes": [],
        "Security & Compliance": [],
        "Features": [],
        "Bug Fixes": [],
        "Maintenance & Docs": [],
    }

    for entry in commits:
        msg, _ = sanitize_untrusted_input(entry.get("message", ""), max_chars=300)
        sha = entry.get("sha", "")[:7]
        if not msg:
            continue
        bucket = classify_commit(msg)
        grouped[bucket].append(f"{msg} (`{sha}`)" if sha else msg)

    llm_resp = call_llm(
        system_prompt=(
            "Write a 2-sentence non-technical executive summary for clients based on these release items."
        ),
        user_prompt=json.dumps(grouped),
    )

    if llm_resp.used_fallback:
        exec_summary = (
            f"Release `{version}` includes {len(grouped['Features'])} new feature(s), "
            f"{len(grouped['Security & Compliance'])} security/compliance improvement(s), and "
            f"{len(grouped['Bug Fixes'])} bug fix(es)."
        )
    else:
        exec_summary = llm_resp.content

    return {
        "version": version,
        "total_commits": len(commits),
        "llm_provider": llm_resp.provider,
        "executive_summary": exec_summary,
        "sections": grouped,
    }


def render_markdown(result: Dict[str, Any]) -> str:
    lines = [
        f"## Release Notes — `{result['version']}`",
        "",
        f"### Executive Summary (Client-Facing)",
        result["executive_summary"],
        "",
    ]
    for section, items in result["sections"].items():
        if items:
            lines.append(f"### {section}")
            for item in items:
                lines.append(f"- {item}")
            lines.append("")
    return "\n".join(lines).strip() + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Automated Release Notes Generator")
    parser.add_argument("--version", default="v1.0.0", help="Release version tag")
    parser.add_argument("--commits", required=True, help="Path to JSON commits list")
    parser.add_argument("--output-json", help="Optional path to write JSON output")
    parser.add_argument("--output-md", help="Optional path to write Markdown output")
    args = parser.parse_args()

    commits = json.loads(Path(args.commits).read_text(encoding="utf-8"))
    result = generate_release_notes(args.version, commits)
    md = render_markdown(result)

    if args.output_json:
        Path(args.output_json).write_text(json.dumps(result, indent=2), encoding="utf-8")
    if args.output_md:
        Path(args.output_md).write_text(md, encoding="utf-8")

    print(md)


if __name__ == "__main__":
    main()
