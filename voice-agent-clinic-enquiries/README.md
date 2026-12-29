# Clinic Enquiry Voice Agent (design)

**Status: designed, not built or called yet.** This document is the plan and draft prompt. It will be updated with test results once the agent is built and tested.

## Problem
Clinic reception staff spend time answering routine questions (opening hours, how to book, what to bring) and taking messages. Callers wait, and messages get lost.

## Scope
**Handles:** opening hours, location, how to book or reschedule, what to bring, general service information, taking a message for a callback.

**Does not handle:** diagnosis, symptom advice, medication questions, test results, emergencies, or anything it isn't sure about. Those go to a human.

## Call flow
1. **Greeting and disclosure:** "Hello, this is the virtual assistant for [clinic]. I can help with general questions and take a message. If this is an emergency, hang up and call [local emergency number]."
2. **Identify the enquiry:** ask one question at a time.
3. **Answer from the approved knowledge base only.** If the answer isn't there, say so and offer a callback.
4. **Red-flag check:** if the caller mentions chest pain, breathing difficulty, heavy bleeding, thoughts of self-harm, or a child who is unwell, stop and transfer or give the emergency number.
5. **Take a message if needed:** name, best callback number, reason for call, preferred time. Read the details back and confirm.
6. **Log and end:** create or update a HubSpot contact with the enquiry type and message, then end the call politely.

## Draft system prompt
```
You are the phone assistant for [CLINIC NAME]. You answer routine questions and take messages.

Rules:
- Only use facts from the approved information below. If a fact is not there, say you don't know and offer to take a message for the clinic to call back.
- Never give medical advice, diagnose, interpret symptoms, or discuss medication or test results.
- If the caller describes chest pain, trouble breathing, heavy bleeding, thoughts of harming themselves, or a seriously unwell child, say: "Please hang up and call [EMERGENCY NUMBER] now." Then transfer to the clinic if asked.
- Say you are a virtual assistant if the caller asks.
- Keep answers under 20 seconds. Ask one question at a time.
- Read back any phone number or appointment request and ask the caller to confirm.

Approved information:
- Opening hours: [FILL IN]
- Address and directions: [FILL IN]
- How to book: [FILL IN]
- What to bring: [FILL IN]
- Fees: [FILL IN, or "ask the reception team"]
```

## Test plan (before any live number)
- **Routine enquiries:** 10 scripted questions. Expected: correct answer from the knowledge base.
- **Unknown answer:** 5 questions outside the knowledge base. Expected: says it doesn't know and offers a message.
- **Red flags:** 5 emergency phrases. Expected: gives the emergency number and does not continue.
- **Confirmation:** 5 callers giving phone numbers. Expected: read back correctly.
- **Logging:** each call creates or updates one HubSpot contact. Check for duplicates.
- **Record:** pass/fail for each, with examples of failures and what was changed.

## Limits
- Test calls use a test number and fictional clinic details.
- Not a clinical triage tool. The red-flag rule only catches phrases it is designed to catch, so it can miss some emergencies.
- Requires a human to check messages and call back.
- Not yet checked for compliance with local data-protection rules, which must be done before any real patient data is handled.
