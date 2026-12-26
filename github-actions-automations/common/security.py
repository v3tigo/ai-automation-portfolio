"""Security utilities: PHI redaction, secret scanning, and prompt-injection sanitization."""

from __future__ import annotations

import re
from typing import Dict, List, Tuple


PHI_PATTERNS: List[Tuple[str, re.Pattern[str], str]] = [
    (
        "ssn",
        re.compile(r"\b\d{3}-\d{2}-\d{4}\b"),
        "[REDACTED_SSN]",
    ),
    (
        "mrn",
        re.compile(
            r"\b(?:MRN|Medical Record(?:\s*Number|#)?|Patient\s*ID)\s*[:#-]?\s*[A-Z0-9-]{4,15}\b",
            re.IGNORECASE,
        ),
        "[REDACTED_MRN]",
    ),
    (
        "dob",
        re.compile(
            r"\b(?:DOB|Date of Birth|Birthdate)\s*[:#-]?\s*\d{1,4}[-/]\d{1,2}[-/]\d{1,4}\b",
            re.IGNORECASE,
        ),
        "[REDACTED_DOB]",
    ),
    (
        "email",
        re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
        "[REDACTED_EMAIL]",
    ),
    (
        "phone",
        re.compile(r"(?:\+?\d{1,3}[\s.-]?)?\(?\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{4}\b"),
        "[REDACTED_PHONE]",
    ),
    (
        "patient_name",
        re.compile(
            r"\b(Patient(?:\s+Name)?)\s*:\s*([A-Z][a-z]+(?:\s+[A-Z][a-z]+){1,2})\b"
        ),
        r"\1: [REDACTED_NAME]",
    ),
    (
        "address",
        re.compile(
            r"\b\d{1,5}\s+[A-Za-z0-9.\s]{2,30}\s+(?:Street|St|Avenue|Ave|Road|Rd|Boulevard|Blvd|Drive|Dr|Lane|Ln|Way)\b",
            re.IGNORECASE,
        ),
        "[REDACTED_ADDRESS]",
    ),
]

SECRET_PATTERNS: List[Tuple[str, re.Pattern[str]]] = [
    ("openai_key", re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_-]{20,}\b")),
    ("anthropic_key", re.compile(r"\bsk-ant-[A-Za-z0-9_-]{20,}\b")),
    ("github_pat", re.compile(r"\b(?:ghp|gho|ghu|ghs)_[A-Za-z0-9]{20,}\b")),
    ("github_fine_pat", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b")),
    ("aws_access_key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("slack_token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b")),
    (
        "generic_secret_assignment",
        re.compile(
            r"""(?i)\b(?:api_key|secret_key|auth_token|password|private_key)\s*[:=]\s*["'][A-Za-z0-9_/+=-]{12,}["']"""
        ),
    ),
]

INJECTION_PATTERNS: List[Tuple[str, re.Pattern[str]]] = [
    (
        "ignore_instructions",
        re.compile(r"ignore\s+(?:all\s+)?(?:previous|prior|above)\s+instructions", re.IGNORECASE),
    ),
    (
        "system_prompt_override",
        re.compile(r"(?:reveal|override|bypass)\s+(?:the\s+)?system\s+prompt", re.IGNORECASE),
    ),
    (
        "shell_substitution",
        re.compile(r"\$\([^)]+\)|`[^`]+`"),
    ),
]


def redact_phi(text: str) -> Tuple[str, Dict[str, int]]:
    """Redact common PHI identifiers before any external LLM call or logging."""
    redacted = text
    counts: Dict[str, int] = {}
    for label, pattern, replacement in PHI_PATTERNS:
        redacted, n = pattern.subn(replacement, redacted)
        if n > 0:
            counts[label] = n
    return redacted, counts


def scan_for_secrets(text: str) -> List[Dict[str, str]]:
    """Scan text or diffs for leaked API keys, tokens, or hardcoded credentials."""
    findings: List[Dict[str, str]] = []
    for line_no, line in enumerate(text.splitlines(), start=1):
        for secret_type, pattern in SECRET_PATTERNS:
            match = pattern.search(line)
            if match:
                token = match.group(0)
                preview = token[:6] + "..." + token[-4:] if len(token) > 12 else "***"
                findings.append(
                    {
                        "type": secret_type,
                        "line": str(line_no),
                        "preview": preview,
                    }
                )
    return findings


def sanitize_untrusted_input(text: str, max_chars: int = 8000) -> Tuple[str, List[str]]:
    """Sanitize untrusted issue/PR text and flag suspected prompt-injection patterns."""
    cleaned = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", "", text)
    if len(cleaned) > max_chars:
        cleaned = cleaned[:max_chars] + "\n...[TRUNCATED]"

    flags: List[str] = []
    for label, pattern in INJECTION_PATTERNS:
        if pattern.search(cleaned):
            flags.append(label)
    return cleaned, flags
