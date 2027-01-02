# AI Automation Portfolio

Workflow and AI automations for admin-heavy work — intake, documents,
triage, bookings and ops — built with n8n, Make, Zapier and Python.
I'm Daniel Kienabere-Kalada, an automation builder in Nigeria (final-year
MBBS student; the health builds below are a differentiator, not the whole
story). Every project has a status, and every status is checked against
what was actually run.

**Start here:** [DEMO.md](DEMO.md) is a guided tour — the fastest way to
see the flagships run, most in about a minute with no API key.

**Status key:** ✅ Tested on sample data · 🧪 Partly tested · 📐 Designed, not yet built

## Client work

| Project | What it does | Status |
|---|---|---|
| [Law firm client intake](law-firm-intake/README.md) | Enquiry form → Sheets log → email alert, built for Kindle Associates | ✅ Tested with test data |

## Automation builds

| Project | Category | What it does | Status | Demo |
|---|---|---|---|---|
| [WhatsApp booking agent](https://github.com/v3tigo/whatsapp-booking-agent) | WhatsApp, scheduling, n8n | Conversation state machine, availability checks, reminders, no-show risk flags | ✅ 35 tests, sample data | README demo |
| [AI revenue ops autopilot](https://github.com/v3tigo/ai-revenue-ops-autopilot) | CRM, RevOps, n8n | Lead intake, dedupe, explainable scoring, proposal guardrails, payment chasing | ✅ 29 tests, sample data | README demo |
| [E-commerce ops autopilot](https://github.com/v3tigo/ecommerce-ops-autopilot) | E-commerce, fulfilment, n8n | Order risk scoring, warehouse allocation, returns and abandoned-checkout recovery drafts | ✅ 27 tests, sample data | README demo |
| [n8n workflow templates](https://github.com/v3tigo/n8n-workflows) | n8n, low-code | 8 importable templates (lead intake, WhatsApp reminders, invoice capture, support triage…) with setup guides and sample payloads, plus a shared error handler | ✅ JSON validated in CI, 16 tests | [DEMO.md](https://github.com/v3tigo/n8n-workflows/blob/main/DEMO.md) |
| [AI automation starter](https://github.com/v3tigo/ai-automation-starter) | Engine, GitHub Actions | Reusable engine: Pydantic schemas, human-in-the-loop routing, HMAC webhooks, idempotency | ✅ Tested in CI | [Tour §1](DEMO.md) |
| [Inbox triage agent](https://github.com/v3tigo/inbox-triage-agent) | Email/support ops | Priority + SLA-breach detection, reply drafts for human review — sends nothing itself | ✅ Tested on sample inbox | [Tour §4](DEMO.md) |
| [PDF invoice processor](https://github.com/v3tigo/pdf-invoice-processor) | Finance, documents | Extracts line items, reconciles totals, flags duplicates and high-value invoices | ✅ Tested with sample files | [DEMO.md](https://github.com/v3tigo/pdf-invoice-processor/blob/main/DEMO.md) |
| [RAG assistant + eval harness](https://github.com/v3tigo/rag-eval-pipeline) | AI, CI | Answers from source documents with strict citations; golden-dataset eval gate in CI | ✅ Tested in CI | [Tour §2](DEMO.md) |
| [Lead enrichment pipeline](https://github.com/v3tigo/lead-enrichment-pipeline) | Sales ops | ICP scoring, pain-point notes and outreach drafts for human review | ✅ Tested on sample data | [DEMO.md](https://github.com/v3tigo/lead-enrichment-pipeline/blob/main/DEMO.md) |
| [Data cleaning ETL](https://github.com/v3tigo/data-cleaning-etl-ai) | Data quality, CRM | Normalises and dedupes messy CRM exports, quarantines bad rows with an audit report | ✅ Tested on sample exports | [Tour §5](DEMO.md) |
| [CRM lead follow-up](https://github.com/v3tigo/crm-lead-followup) | CRM, sales ops | Picks the next action per lead, flags duplicates/missing data, drafts messages | 🧪 Dry-run prototype | — |
| [YouTube Shorts pipeline](https://github.com/v3tigo/youtube-shorts-pipeline) | Content automation | Topic → script → images → captioned video, human approval at each step | 🧪 Tested against stand-in services | — |

## Healthcare builds (differentiator)

| Project | What it does | Status |
|---|---|---|
| [Clinic intake triage](https://github.com/v3tigo/clinic-patient-intake-ai) | Masks identifiers before any LLM call, deterministic red-flag escalation, clinician handoff notes | 🧪 Decision-support prototype |
| [SOAP notes](https://github.com/v3tigo/clinical-soap-notes-ai) | Consultation transcript → structured note + patient summary, clinician sign-off always required | 🧪 Prototype on sample transcripts |
| [Prior-auth appeal builder](https://github.com/v3tigo/prior-auth-appeal-ai) | Completeness checks + evidence-grounded appeal drafts for clinician sign-off | 🧪 Prototype on sample cases |
| [Clinic enquiry call handler](https://github.com/v3tigo/clinic-enquiry-call-handler) | Backend logic for a clinic voice agent: validates call records, flags red flags, builds CRM fields | 🧪 Tested on sample calls only |
| [Clinic enquiry voice agent](voice-agent-clinic-enquiries/README.md) | Design + test record for phone enquiries with CRM logging | 📐 Designed; not built or called yet |

## Limits across all projects

- Working prototypes, tested on sample or test data only. No live patient,
  client or customer data is used, and no production results are claimed.
- Healthcare projects are decision-support prototypes, not medical devices.
  No HIPAA or other regulatory compliance is claimed.
- Anything irreversible (sending, booking, paying) sits behind a human
  approval step or stays a draft.
- Some projects depend on paid APIs or accounts that I have not run end
  to end; each README says exactly what was and wasn't run.

## How I build

Problem → design → build → test → document limits. Secrets are never
committed; credentials in templates are placeholders.

📫 danielvicky952@gmail.com · Profile: [github.com/v3tigo](https://github.com/v3tigo)
