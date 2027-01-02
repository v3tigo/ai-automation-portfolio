# Demo Tour — Start Here

Back to the [README](README.md) for the full project index and status key.

This portfolio is a set of honestly-labelled prototypes on sample/test data.
No live patient, client or customer data is used anywhere. Below is the
fastest way to see each flagship actually run. Most demos need no API key
(dry-run mode) and take about a minute.

## 1. Automation engine — ai-automation-starter

Reusable engine behind the rest: schema validation, idempotency,
human-in-the-loop routing, signed callbacks.

```bash
git clone https://github.com/v3tigo/ai-automation-starter
cd ai-automation-starter && pip install -e ".[dev]"
ai-automate --payload samples/lead_triage.json --dry-run
```

Watch a high-priority qualified lead get routed to `human_review` instead of
auto-acted on. Full captured output in that repo's README.

## 2. Grounded RAG + eval gate — rag-eval-pipeline

```bash
git clone https://github.com/v3tigo/rag-eval-pipeline
cd rag-eval-pipeline && pip install -e ".[dev]"
rag-eval --dry-run --min-pass-rate 0.80
```

BM25 retrieval, strict citations (hallucinated source IDs stripped), and a
golden-dataset gate measuring recall, citation accuracy and refusal on
unanswerable questions.

## 3. Invoice checks — pdf-invoice-processor

See its [DEMO.md](https://github.com/v3tigo/pdf-invoice-processor/blob/main/DEMO.md):
sample invoices in `dropzone/` trigger duplicate-number and ≥$1,000
high-value flags, with deterministic `subtotal + tax == total` reconciliation.

## 4. Inbox triage — inbox-triage-agent

```bash
git clone https://github.com/v3tigo/inbox-triage-agent
cd inbox-triage-agent
PYTHONPATH=src python3 -m inbox_triage.cli --input samples/inbox_batch.json
```

Priority scoring (P0–P3), SLA-breach detection, prompt-injection flagging,
and draft replies that always require human review — nothing auto-sends.

## 5. Messy CRM cleanup — data-cleaning-etl-ai

```bash
git clone https://github.com/v3tigo/data-cleaning-etl-ai
cd data-cleaning-etl-ai
PYTHONPATH=src python3 -m data_etl.cli --input samples/dirty_crm.csv
```

5 dirty rows in → 2 clean, 1 duplicate removed, 3 quarantined with an audit
report explaining why.

## 6. Lead enrichment drafts — lead-enrichment-pipeline

See its [DEMO.md](https://github.com/v3tigo/lead-enrichment-pipeline/blob/main/DEMO.md):
batch ICP scoring + pain points + outreach drafts for human review. Sends
nothing.

## 7. n8n workflow templates — n8n-workflows

Eight importable templates (lead intake → CRM, WhatsApp booking reminders,
invoice capture, support triage, review requests, abandoned cart, meeting
follow-up, shared error handler), each with a setup guide and sample
payload. Every workflow JSON is validated in CI (structure, connections,
placeholder credentials only). See its
[DEMO.md](https://github.com/v3tigo/n8n-workflows/blob/main/DEMO.md) for
import-and-test walkthroughs.

## 8. Booking, revenue and store ops — the three autopilots

Each is Python stdlib only, runs offline on sample data, and ships its
n8n workflow alongside:

- [whatsapp-booking-agent](https://github.com/v3tigo/whatsapp-booking-agent)
  — booking conversation state machine, availability, reminders, no-show
  risk. 35 tests.
- [ai-revenue-ops-autopilot](https://github.com/v3tigo/ai-revenue-ops-autopilot)
  — lead intake, dedupe, explainable scoring, proposal guardrails, payment
  chasing. 29 tests.
- [ecommerce-ops-autopilot](https://github.com/v3tigo/ecommerce-ops-autopilot)
  — order risk scoring, warehouse allocation, returns, abandoned-checkout
  recovery drafts. 27 tests.

Clone any of them and follow the README quickstart; the demo output in
each README is from an actual run.

## 9. Health differentiator — clinic-patient-intake-ai

```bash
git clone https://github.com/v3tigo/clinic-patient-intake-ai
cd clinic-patient-intake-ai && pip install -e ".[dev]"
clinic-intake --input samples/intake_batch.json --dry-run
```

PHI masked before any LLM call, deterministic red-flag escalation
(e.g. chest pain → emergent, Emergency department), structured clinician
handoff. Decision-support prototype only — not a medical device, no
regulatory compliance claimed.

## In this repo

- [Law firm client intake](law-firm-intake/README.md) — form → Sheets log →
  email alert, tested with test data.
- [YouTube Shorts pipeline](https://github.com/v3tigo/youtube-shorts-pipeline)
  — topic → script → images → captioned video with approvals, tested
  against stand-in services. (An older copy also lives in this repo; the
  standalone repo is canonical.)
- [Clinic enquiry voice agent](voice-agent-clinic-enquiries/README.md) —
  designed, not yet built or called; listed honestly as such.

## How to judge this portfolio

Every project states its status and limits in its README, ships tests where
it has code, and keeps a human approving anything irreversible. Roadmap
issues on each repo show what is genuinely next — including the gaps.
