# AI Automation Portfolio

Prototype automations for admin-heavy work, built by a final-year medical student with AI assistance. Every project has a status, and every status is checked against what was actually run.

**Status key:** ✅ Tested on sample data · 🧪 Partly tested · 📐 Designed, not yet built

## Projects

| Project | Category | What it does | Status |
|---|---|---|---|
| [YouTube Shorts pipeline](youtube-shorts-pipeline/README.md) | Content automation, AI, Telegram | Topic → script → images → captioned video, with approvals | 🧪 Tested against stand-in services |
| [Law firm client intake](law-firm-intake/README.md) | Intake, Make, Sheets | Form → Sheets log → email alert | ✅ Tested with test data |
| [PDF invoice processor](https://github.com/v3tigo/pdf-invoice-processor) | Finance, data extraction | Checks totals, flags duplicate invoices | ✅ Tested with sample files |
| [RAG assistant + eval harness](https://github.com/v3tigo/rag-eval-pipeline) | AI, CI | Answers from source documents, CI quality gate | ✅ Tested in CI |
| [Clinic intake triage](https://github.com/v3tigo/clinic-patient-intake-ai) | Healthcare, AI | Masks identifiers, flags red-flag symptoms for review | 🧪 Decision-support prototype |
| [SOAP notes](https://github.com/v3tigo/clinical-soap-notes-ai) | Healthcare, AI | Drafts notes that need clinician sign-off | 🧪 Prototype |
| [n8n workflows](https://github.com/v3tigo/n8n-workflows) | CRM / ops / support | Error alerts, PR notices, support triage, receipt capture | 🧪 Imported; end-to-end runs being confirmed |
| [Clinic enquiry voice agent](voice-agent-clinic-enquiries/README.md) | Voice agents, healthcare | Answers routine clinic enquiries by phone and logs them to a CRM | 📐 Designed; not built or called yet |

## What I'm working on next
- A voice agent for clinic enquiries, built on ElevenLabs' agent product, with CRM logging. Test plan and limits will be published before any live calls.

## Limits across all projects
- Tested on sample or test data only. No live patient, client or customer data is used.
- Healthcare projects are decision-support prototypes, not medical devices. No HIPAA or other regulatory compliance is claimed.
- Some projects depend on paid APIs or accounts that I have not run end to end.
- AI assistance is disclosed in each project.

## How I build
Problem → design → build → test → document limits. Secrets are never committed.

📫 Danielvicky952@gmail.com · Profile: [github.com/v3tigo](https://github.com/v3tigo)
