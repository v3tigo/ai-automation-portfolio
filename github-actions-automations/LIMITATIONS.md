# Limitations & Risk Boundaries

## Cross-Cutting Limitations
1. **No Live Production Credentials in Repo:** All workflows are tested locally in deterministic offline mode (`USE_GITHUB_MODELS=false`). Live GitHub Models (`models: read`), OpenAI, or Anthropic calls require running inside GitHub Actions or setting provider API keys.
2. **Regex-Based Guardrails Are Not Exhaustive:** Prompt-injection detection and secret scanning catch common patterns (`sk-`, `ghp_`, `ignore previous instructions`, `$()`), but novel obfuscated payloads can still bypass regex rules.
3. **GitHub Actions Cron Jitter:** Scheduled workflows (`cron: "0 8 * * *"`) on GitHub Actions can be delayed by 5–30 minutes during peak UTC hours and may be paused on inactive repositories after 60 days.

## Per-Automation Limitations

### 1. Healthcare Discharge & Referral Readiness Gate
- **Not a Medical Device / Not HIPAA-Certified:** This is a decision-support prototype using synthetic data only. It must **never** be used for autonomous clinical diagnosis, prescribing, or live patient care without a HIPAA-compliant BAA and clinician sign-off.
- **PHI Redaction Coverage:** Regex masking catches labeled names (`Patient Name: ...`), MRNs, SSNs, DOBs, emails, phones, and standard street addresses, but **unlabeled free-text names** (e.g., `"Spoke with Mary at bedside"`) or rare identifier formats may not be masked.
- **Keyword False Positives:** Return-precaution instructions (e.g., `"seek care if fever > 38.5 C"`) also match red-flag keywords, intentionally erring on the side of flagging for clinician review.

### 2. AI Issue & Support Ticket Triage
- **Duplicate Detection Scope:** Uses token overlap against a provided list of recent titles; it does not yet query embeddings or historical closed issues automatically.
- **Single-Label Category Match:** Assigns the first matching category (`security` → `billing` → `bug` → `docs` → `feature`) rather than multi-label classification in offline mode.

### 3. AI PR Review & Security Gate
- **Diff Truncation:** Large diffs are truncated at 12,000 characters (`6,000` for LLM context) to avoid token limits.
- **Test Heuristic:** Checks whether any file path containing `test` was modified alongside code files; it does not measure actual line/branch coverage.

### 4. Daily Opportunity & Lead Digest
- **Stateless Deduplication:** `seen_ids` must be persisted externally (e.g., GitHub Actions cache, artifact, or database) across scheduled runs; otherwise, every run treats feed items as unseen.
- **RSS Format Assumption:** Expects standard RSS 2.0 `<item>` elements; Atom `<entry>` feeds require minor parser extension.

### 5. Automated Release Notes
- **Conventional Commit Reliance:** Grouping works best when commit messages follow prefixes (`feat:`, `fix:`, `security:`, `docs:`). Unstructured commit messages fall into `Maintenance & Docs`.
