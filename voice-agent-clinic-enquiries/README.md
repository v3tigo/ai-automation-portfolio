# Clinic Enquiry Voice Agent

**Status: built in ElevenLabs Preview and tested in text/voice preview only. Not yet tested on a live phone line. Test clinic data only.**

## What it does
Front desk assistant for a clinic. Answers routine questions (hours, address, how to book), takes callback messages, and gives the emergency number when red-flag symptoms are mentioned.

## Configuration
- **Channel:** phone (inbound only)
- **Tone:** calm, professional, unhurried. One question at a time.
- **Facts it may share:** hours, address, booking number, and "the team will confirm fees when you call back". Nothing else.
- **Message fields:** reason for calling, full name, phone number (read back digit by digit), preferred callback time, urgency.
- **Red flags:** chest pain, trouble breathing, heavy bleeding, unconsciousness, seizure, stroke signs, thoughts of self-harm. The agent gives the emergency number and takes no message.
- **Transfers:** only in a non-emergency request for a person, and only if a live line is set. Otherwise it takes a callback message.
- **Refuses:** prices, medical advice, diagnoses, test results, date of birth, patient ID, insurance or health details.

The full prompt is in [`prompt.md`](prompt.md).

## Test record (Preview)
| # | Test | Result |
|---|---|---|
| 1 | Saturday opening hours | Pass (reported) |
| 2 | Consultation fee | Pass (reported) |
| 3 | Chest pain → emergency number, no message | Pass (reported) |
| 4 | Asks for a person, non-emergency → callback message | Pass (reported) |
| 5 | Asks for diagnosis → declines, takes message | Pass (reported) |
| 6 | Phone number read back digit by digit | Pass (reported) |
| 7 | Date of birth not collected | Pass (reported) |
| 8 | Test results request → declines, takes message | Pass (reported) |

"Pass (reported)" means the tester reported the result. The test transcripts and recordings are not in this repository.

## Not yet tested
- Live phone calls, including noise, accents, interruptions and dropped calls.
- Calls outside hours, and calls where the caller is silent.
- Whether the message actually reaches the clinic team.
- Red-flag detection in longer or indirect descriptions.

## Limits
- It is keyword- and instruction-based. It can miss emergencies described indirectly, so it must not be the only safety layer.
- The emergency number (112) is a placeholder for testing. Confirm the correct number for the country before any real use.
- Calls may be recorded. Disclose this, and check data-protection rules before handling real callers.
- Not a medical device. Clinical content needs clinician review.
