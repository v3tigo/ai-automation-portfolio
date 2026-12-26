"""Healthcare Ops Automation: Discharge & Referral Readiness Checker with PHI Redaction Gate."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from common.llm_client import call_llm
from common.security import redact_phi, sanitize_untrusted_input

RED_FLAG_RULES = [
    ("cardiopulmonary_chest_pain", re.compile(r"\b(chest pain|angina|crushing pressure)\b", re.I)),
    ("respiratory_distress", re.compile(r"\b(shortness of breath|dyspnea|hypoxia|spo2\s*<?\s*90)\b", re.I)),
    ("neurological_deficit", re.compile(r"\b(facial droop|slurred speech|hemiparesis|sudden weakness|syncope)\b", re.I)),
    ("sepsis_infection", re.compile(r"\b(fever\s*(?:>|above)?\s*38\.?5|rigors|sepsis|hypotension)\b", re.I)),
    ("mental_health_crisis", re.compile(r"\b(suicidal|self-harm|harming myself)\b", re.I)),
]

REQUIRED_SECTIONS = {
    "diagnosis": re.compile(r"\b(diagnosis|assessment|impression)\b", re.I),
    "medications": re.compile(r"\b(medications?|rx|prescriptions?|med reconciliation)\b", re.I),
    "allergies": re.compile(r"\b(allergies|nkda|drug allergy)\b", re.I),
    "follow_up": re.compile(r"\b(follow[- ]?up|return to clinic|appointment|days?)\b", re.I),
    "return_precautions": re.compile(r"\b(return precautions|warning signs|seek immediate care|er if)\b", re.I),
}


def analyze_clinical_note(raw_text: str) -> Dict[str, Any]:
    """Screen a clinical discharge or referral note for PHI, red flags, and completeness."""
    cleaned, injection_flags = sanitize_untrusted_input(raw_text, max_chars=12000)
    redacted_text, phi_counts = redact_phi(cleaned)

    red_flags = [
        name for name, pattern in RED_FLAG_RULES if pattern.search(redacted_text)
    ]
    missing_sections = [
        section
        for section, pattern in REQUIRED_SECTIONS.items()
        if not pattern.search(redacted_text)
    ]

    # Readiness score: start at 100, -15 per missing section, -25 if unaddressed red flags
    readiness_score = max(0, 100 - (len(missing_sections) * 15) - (25 if red_flags else 0))

    if red_flags:
        triage_tier = "URGENT_CLINICIAN_REVIEW"
    elif missing_sections:
        triage_tier = "HOLD_INCOMPLETE_PACKET"
    else:
        triage_tier = "READY_FOR_CLINICIAN_SIGNOFF"

    llm_resp = call_llm(
        system_prompt=(
            "You are a clinical operations assistant. Summarize ONLY the de-identified "
            "discharge/referral note into 3 concise bullet points and list any missing "
            "handoff items. Do NOT diagnose or prescribe. Mark output for clinician sign-off."
        ),
        user_prompt=f"De-identified note:\n{redacted_text}",
    )

    if llm_resp.used_fallback:
        summary_lines = [
            f"- **Triage Tier:** `{triage_tier}` (Readiness Score: {readiness_score}/100)",
            f"- **Red Flags Detected:** {', '.join(red_flags) if red_flags else 'None detected'}",
            f"- **Missing Handoff Sections:** {', '.join(missing_sections) if missing_sections else 'All 5 required sections present'}",
        ]
        ai_summary = "\n".join(summary_lines)
    else:
        ai_summary = llm_resp.content

    return {
        "disclaimer": "DECISION_SUPPORT_ONLY — REQUIRES_CLINICIAN_SIGNOFF. Not a medical device.",
        "triage_tier": triage_tier,
        "readiness_score": readiness_score,
        "phi_redacted_counts": phi_counts,
        "red_flags": red_flags,
        "missing_sections": missing_sections,
        "injection_flags": injection_flags,
        "llm_provider": llm_resp.provider,
        "llm_model": llm_resp.model,
        "summary": ai_summary,
        "redacted_note_preview": redacted_text[:1000],
    }


def render_markdown(result: Dict[str, Any]) -> str:
    phi_str = (
        ", ".join(f"{k}: {v}" for k, v in result["phi_redacted_counts"].items())
        or "None detected"
    )
    flags_str = ", ".join(result["red_flags"]) if result["red_flags"] else "None"
    missing_str = (
        ", ".join(result["missing_sections"]) if result["missing_sections"] else "None"
    )
    return (
        f"## Healthcare Discharge & Referral Readiness Report\n\n"
        f"> **{result['disclaimer']}**\n\n"
        f"| Metric | Value |\n"
        f"| --- | --- |\n"
        f"| Triage Tier | `{result['triage_tier']}` |\n"
        f"| Readiness Score | **{result['readiness_score']}/100** |\n"
        f"| PHI Masked Before LLM | {phi_str} |\n"
        f"| Red Flags | {flags_str} |\n"
        f"| Missing Handoff Sections | {missing_str} |\n"
        f"| Model Provider | `{result['llm_provider']}` (`{result['llm_model']}`) |\n\n"
        f"### Structured Summary\n{result['summary']}\n"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Healthcare discharge & referral readiness checker")
    parser.add_argument("--input", required=True, help="Path to clinical note text file")
    parser.add_argument("--output-json", help="Optional path to write JSON result")
    parser.add_argument("--output-md", help="Optional path to write Markdown report")
    args = parser.parse_args()

    raw_text = Path(args.input).read_text(encoding="utf-8")
    result = analyze_clinical_note(raw_text)
    md = render_markdown(result)

    if args.output_json:
        Path(args.output_json).write_text(json.dumps(result, indent=2), encoding="utf-8")
    if args.output_md:
        Path(args.output_md).write_text(md, encoding="utf-8")

    print(md)


if __name__ == "__main__":
    main()
