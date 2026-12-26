# GitHub Actions AI Automations Suite

Production-ready, zero-dependency Python + GitHub Actions templates designed to eliminate operational bottlenecks for individuals, agencies, engineering teams, and healthcare operations.

## Included Automations

| Automation | Bottleneck Solved | Workflow File | Script |
| --- | --- | --- | --- |
| **Healthcare Discharge & Referral Gate** | Delayed handoffs, missing discharge items, accidental PHI exposure | [healthcare-discharge-triage.yml](../.github/workflows/healthcare-discharge-triage.yml) | [triage.py](healthcare_discharge_triage/triage.py) |
| **AI Issue & Support Ticket Triage** | Manual ticket sorting, missed SLA breaches, duplicate reports | [ai-issue-triage.yml](../.github/workflows/ai-issue-triage.yml) | [triage.py](issue_triage/triage.py) |
| **AI PR Review & Security Gate** | Repetitive first-pass code reviews, leaked API keys, missing tests | [ai-pr-review.yml](../.github/workflows/ai-pr-review.yml) | [review.py](pr_review/review.py) |
| **Daily Opportunity & Lead Digest** | Manual daily scanning of job/RFP RSS feeds | [daily-opportunity-digest.yml](../.github/workflows/daily-opportunity-digest.yml) | [digest.py](opportunity_digest/digest.py) |
| **Automated Release Notes** | Writing technical + client-facing changelogs by hand | [ai-release-notes.yml](../.github/workflows/ai-release-notes.yml) | [generator.py](release_notes/generator.py) |
| **CI Security & Unit Test Gate** | Silent regressions in rules, PHI masking, or injection guards | [ci-tests.yml](../.github/workflows/ci-tests.yml) | [test_all_automations.py](tests/test_all_automations.py) |

## Architecture & Security Design

```mermaid
flowchart LR
  A[GitHub Event / Cron / Dispatch] --> B[Sanitize & Redact PHI / Secrets]
  B --> C[Deterministic Rules & Scoring]
  C --> D{LLM Provider Available?}
  D -->|GITHUB_TOKEN models:read| E[GitHub Models]
  D -->|Secret Set| F[OpenAI / Anthropic]
  D -->|Offline / CI| G[Deterministic Fallback]
  E & F & G --> H[Markdown Report + JSON Artifact]
```

- **Zero Secrets Required on GitHub:** Workflows use `permissions: models: read` with `GITHUB_TOKEN` (GitHub Models) by default, and automatically fall back to `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, or deterministic rule-based mode.
- **Prompt-Injection Defense:** Untrusted issue/PR text is passed through environment variables (never interpolated into bash `run:` strings) and scanned by [`sanitize_untrusted_input`](common/security.py).
- **Healthcare Guardrail:** [`redact_phi`](common/security.py) masks names, MRNs, SSNs, DOBs, phone numbers, emails, and street addresses *before* any external LLM call.

## Documentation
- [Demos (Captured Inputs & Outputs)](DEMOS.md)
- [Limitations & Failure Modes](LIMITATIONS.md)
- [Test Results](TEST_RESULTS.md)
