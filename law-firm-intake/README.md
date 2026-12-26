# Law Firm Client Intake Automation

**Status:** working prototype, tested with test data. Not in live use.

## Problem
Enquiries arrive by WhatsApp, phone and walk-in, so they can be missed or not followed up.

## Solution
A receptionist logs each enquiry in one short form. It is saved to a sheet and the responsible person is alerted.

## Architecture
```mermaid
flowchart LR
  A[Receptionist] --> B[Tally form] --> C[Make webhook]
  C --> D[Google Sheets row] --> E[Gmail alert with WhatsApp link]
```

## Stack
Tally, Make, Google Sheets, Gmail. No AI component in this version. Built with AI assistance.

## Form fields
Client name, phone, channel, matter type, one-line summary, urgent, consent.

## Setup
1. Create the form with the fields above.
2. In Make, add a Custom Webhook and add its URL to the form's webhooks.
3. Create a sheet with columns: Date, Client name, Phone, Channel, Matter type, Summary, Urgent, Consent, Status.
4. Add "Google Sheets: Add a Row" (value input option: RAW) and "Gmail: Send an Email".
5. Submit one test entry to learn the fields, map them, then activate.

Keep webhook URLs, sheet IDs and account details out of this repository.

## Demo (Synthetic Test Run)
**Sample Tally Webhook Payload:**
```json
{
  "client_name": "Alex Rivera (Test)",
  "phone": "+1-555-0142",
  "channel": "WhatsApp",
  "matter_type": "Contract Review",
  "summary": "Needs NDA review before Friday signing",
  "urgent": "Yes",
  "consent": "Yes"
}
```
**Resulting Sheet Row & Gmail Alert:**
- Sheet row appended with `Status: New` and `valueInputOption=RAW`.
- Email sent to intake lead with `https://wa.me/15550142` quick-reply link.

## Testing
- End-to-end submission: passed.
- Found and fixed: `400 INVALID_ARGUMENT`, `valueInputOption` missing on the Sheets step.
- Not yet tested: missing data, duplicates, service outages.

## Privacy and limitations
- Do not enter sensitive case details. Restrict sheet access.
- No duplicate detection, retries or error handler yet.
- Depends on staff logging every enquiry.

## Next
Daily follow-up reminder, error handling, duplicate check.
