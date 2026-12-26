# AI Automation Portfolio ⚙️

> Turning repetitive admin into reliable workflows. Built by a final-year medical student.

## 🚀 Projects

### 🤖 [GitHub Actions AI Automations Suite](github-actions-automations/README.md)
`GitHub Events / Cron → Security & PHI Gate → AI / Rule Engine → Artifacts & PR/Issue Comments`
Five production-ready GitHub Actions workflows (Healthcare Discharge & Referral Gate with PHI masking, AI Issue & SLA Triage, AI PR Review & Security Gate, Daily Opportunity Digest, and Automated Release Notes) + CI test suite.
- **Docs:** [Demos](github-actions-automations/DEMOS.md) · [Limitations](github-actions-automations/LIMITATIONS.md) · [Test Results (10/10 passing)](github-actions-automations/TEST_RESULTS.md)

### ⚖️ [Law firm client intake](law-firm-intake/README.md)
`Form → Make → Google Sheets → Email alert`
Logs WhatsApp, phone and walk-in enquiries in one place. ✅ Working prototype

### 🔎 [Daily job alert](job-alert-ai-filter/README.md)
`RSS → AI filter → Email`
Screens a job feed and emails only matches. ✅ Working prototype

### 🧠 [RAG knowledge-base assistant & eval harness](https://github.com/v3tigo/rag-eval-pipeline)
`Markdown docs → BM25 retrieval → cited answers → CI quality gate`
Answers from source documents only, with citation checks and an automated pass-rate gate in GitHub Actions.

### 🧾 [PDF invoice processor](https://github.com/v3tigo/pdf-invoice-processor)
`Invoice PDFs → structured data → checks → CSV/JSON`
Checks subtotal + tax = total, flags duplicate invoice numbers and approvals over $1,000.

### 📈 [Lead enrichment & outreach](https://github.com/v3tigo/lead-enrichment-pipeline)
`Lead CSV → website scrape → ICP score → outreach drafts`
Scores leads 0–100 and drafts personalised outreach, exported via GitHub Actions.

### 🏥 [Clinic patient intake triage](https://github.com/v3tigo/clinic-patient-intake-ai)
`Intake → PHI masking → red-flag escalation → clinician note`
Decision-support prototype only, not a medical device. Masks identifiers before any external LLM call.

### 📝 [Clinical SOAP notes](https://github.com/v3tigo/clinical-soap-notes-ai)
`Transcript → SOAP note → patient summary`
Always requires clinician sign-off. Decision-support prototype only.

## 🏗️ Flagship in planning: Client Operations System
- [ ] Daily follow-up of new enquiries
- [ ] Failure alerts
- [ ] Duplicate detection
- [ ] AI enquiry summary with human review

## 🧭 How I build
**Problem → Design → Build → Test → Document limits**

Test data only. No secrets in the repository. Healthcare projects are prototypes with clinician review, not clinical tools.
