# Demos — Captured Inputs & Outputs

All demos below were executed locally in deterministic mode (`USE_GITHUB_MODELS=false`) using synthetic test data.

---

## 1. Healthcare Discharge & Referral Readiness Gate

**Command:**
```bash
USE_GITHUB_MODELS=false python3 github-actions-automations/healthcare_discharge_triage/triage.py \
  --input github-actions-automations/healthcare_discharge_triage/sample_referral.txt
```

**Input:** Synthetic referral note containing `Patient Name: Jane Doe`, `DOB: 1968-04-12`, `MRN: MRN-884210`, phone, email, address, plus a new complaint of intermittent chest pain.

**Captured Output:**
```markdown
## Healthcare Discharge & Referral Readiness Report

> **DECISION_SUPPORT_ONLY — REQUIRES_CLINICIAN_SIGNOFF. Not a medical device.**

| Metric | Value |
| --- | --- |
| Triage Tier | `URGENT_CLINICIAN_REVIEW` |
| Readiness Score | **75/100** |
| PHI Masked Before LLM | mrn: 1, dob: 1, email: 1, phone: 1, patient_name: 1 |
| Red Flags | cardiopulmonary_chest_pain, respiratory_distress, sepsis_infection |
| Missing Handoff Sections | None |
| Model Provider | `deterministic-offline` (`rule-based-v1`) |

### Structured Summary
- **Triage Tier:** `URGENT_CLINICIAN_REVIEW` (Readiness Score: 75/100)
- **Red Flags Detected:** cardiopulmonary_chest_pain, respiratory_distress, sepsis_infection
- **Missing Handoff Sections:** All 5 required sections present
```

---

## 2. AI Issue & Support Ticket Triage

**Command:**
```bash
USE_GITHUB_MODELS=false python3 github-actions-automations/issue_triage/triage.py \
  --input github-actions-automations/issue_triage/sample_issue.json
```

**Captured Output:**
```markdown
## AI Issue & Ticket Triage

| Field | Value |
| --- | --- |
| Category | `billing` |
| Priority | `P1` (SLA: 4h) |
| Labels | `billing`, `P1`, `possible-duplicate` |
| Possible Duplicates | 500 error on webhook endpoint when payload missing tax field |
| Prompt-Injection Flags | ignore_instructions |

### Triage Notes
- **Auto-summary:** Urgent: 500 error on webhook endpoint blocks all customer invoices
- **Routing:** Route to `billing` owner with `P1` SLA (4h response target).
```

---

## 3. AI PR Review & Security Gate

**Command:**
```bash
USE_GITHUB_MODELS=false python3 github-actions-automations/pr_review/review.py \
  --diff github-actions-automations/pr_review/sample_diff.patch
```

**Captured Output:**
```markdown
## AI PR Review & Security Gate

| Check | Result |
| --- | --- |
| Gate Status | `BLOCK_SECURITY_RISK` |
| Files Changed | 2 |
| Added Lines | 8 |
| Risk Flags | hardcoded_secrets (2), overly_broad_workflow_permissions (write-all), code_changed_without_tests |

### Review Notes
- **Changed files (2):** .github/workflows/deploy.yml, app/client.py
- **Security & Risk Flags:** hardcoded_secrets (2), overly_broad_workflow_permissions (write-all), code_changed_without_tests
- **Gate Decision:** `BLOCK_SECURITY_RISK`
```

---

## 4. Daily Opportunity & Lead Digest

**Command:**
```bash
USE_GITHUB_MODELS=false python3 github-actions-automations/opportunity_digest/digest.py \
  --feed-file github-actions-automations/opportunity_digest/sample_feed.xml
```

**Captured Output:**
```markdown
## Daily Opportunity & Lead Digest

- **Fetched:** 3 | **New:** 3 | **Qualified (≥25):** 2
- **Highlight:** Top match: Healthcare AI Workflow Engineer (Python + GitHub Actions) (Score 100/100)

| Score | Tier | Opportunity | Matched Signals |
| --- | --- | --- | --- |
| 100 | `HIGH_FIT` | [Healthcare AI Workflow Engineer (Python + GitHub Actions)](https://example.com/jobs/101) | github actions, ai, healthcare, python, workflow, api |
| 70 | `HIGH_FIT` | [AI Automation Specialist - Webhook & CRM Pipelines](https://example.com/jobs/102) | automation, ai, python, webhook |
```

---

## 5. Automated Release Notes & Client Changelog

**Command:**
```bash
USE_GITHUB_MODELS=false python3 github-actions-automations/release_notes/generator.py \
  --version v1.2.0 \
  --commits github-actions-automations/release_notes/sample_commits.json
```

**Captured Output:**
```markdown
## Release Notes — `v1.2.0`

### Executive Summary (Client-Facing)
Release `v1.2.0` includes 1 new feature(s), 1 security/compliance improvement(s), and 1 bug fix(es).

### Security & Compliance
- security: block hardcoded API keys in PR review gate (`b2c3d4e`)

### Features
- feat: add healthcare discharge readiness checker with PHI masking (`a1b2c3d`)

### Bug Fixes
- fix: handle missing tax field in webhook triage (`c3d4e5f`)

### Maintenance & Docs
- docs: add limitations and test results for all workflows (`d4e5f6a`)
```
