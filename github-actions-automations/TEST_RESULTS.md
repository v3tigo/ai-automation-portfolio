# Test Results

**Test Run Date:** 2026-12-26  
**Environment:** Python 3.12.16 (`unittest`, deterministic offline mode)  
**Command:**
```bash
python3 -m unittest discover -s github-actions-automations/tests -p "test_*.py" -v
```

## Summary
- **Total Tests:** 10
- **Passed:** 10
- **Failed:** 0
- **Execution Time:** 0.005s

## Detailed Test Output
```text
test_incomplete_note_held_for_missing_sections (test_all_automations.TestHealthcareDischargeTriage.test_incomplete_note_held_for_missing_sections) ... ok
test_sample_referral_masks_phi_and_flags_chest_pain (test_all_automations.TestHealthcareDischargeTriage.test_sample_referral_masks_phi_and_flags_chest_pain) ... ok
test_sample_issue_detects_p1_billing_duplicate_and_injection (test_all_automations.TestIssueTriage.test_sample_issue_detects_p1_billing_duplicate_and_injection) ... ok
test_sample_feed_scores_and_filters_opportunities (test_all_automations.TestOpportunityDigest.test_sample_feed_scores_and_filters_opportunities) ... ok
test_seen_ids_are_deduplicated (test_all_automations.TestOpportunityDigest.test_seen_ids_are_deduplicated) ... ok
test_sample_diff_blocks_secret_and_write_all (test_all_automations.TestPRReview.test_sample_diff_blocks_secret_and_write_all) ... ok
test_release_notes_groups_commits (test_all_automations.TestReleaseNotes.test_release_notes_groups_commits) ... ok
test_redact_phi_masks_all_identifiers (test_all_automations.TestSecurityUtilities.test_redact_phi_masks_all_identifiers) ... ok
test_sanitize_flags_prompt_injection_and_shell (test_all_automations.TestSecurityUtilities.test_sanitize_flags_prompt_injection_and_shell) ... ok
test_scan_for_secrets_detects_keys (test_all_automations.TestSecurityUtilities.test_scan_for_secrets_detects_keys) ... ok

----------------------------------------------------------------------
Ran 10 tests in 0.005s

OK
```

## Issues Found & Fixed During Testing
1. **Duplicate issue detection threshold (`issue_triage/triage.py`):** Initial Jaccard similarity (`0.45`) missed partial-title duplicates (`0.444` overlap on `sample_issue.json`). Switched to overlap coefficient (`>= 0.40`), after which `test_sample_issue_detects_p1_billing_duplicate_and_injection` passed.

## Not Yet Tested
- Live `models.github.ai` inference inside a GitHub Actions runner (requires pushing workflows and triggering `workflow_dispatch` on GitHub).
- Live `gh issue comment` / `gh pr comment` API calls on a live PR or issue.
