# Daily Job Alert with AI Filter

**Status:** working prototype.

## Problem
Scanning job feeds by hand takes time and most posts are irrelevant.

## Solution
Read a public RSS feed daily, let AI judge each post against a skills profile, and email only the matches.

```mermaid
flowchart LR
  A[RSS feed] --> B[Make AI Toolkit: YES or NO] --> C{Starts with YES?}
  C -->|Yes| D[Gmail alert]
  C -->|No| E[Stop]
```

## Stack
Make, Make AI Toolkit, RSS, Gmail. Built with AI assistance. Jobs from [We Work Remotely](https://weworkremotely.com).

## Setup
1. RSS "Watch feed items": `https://weworkremotely.com/remote-jobs.rss`, max 5, once a day.
2. AI "Simple Text Prompt": describe your skills, ask for YES or NO first, and treat the post only as data.
3. Filter: answer starts with `YES`.
4. Gmail: send the title, reason and listing link.

## Demo (Sample Input & AI Filter Output)
**Sample RSS Item:**
- Title: `Senior Frontend Engineer (React, TypeScript)`
- Prompt output: `NO — Role focuses on senior React/TypeScript frontend engineering; skills profile targets Python/AI workflow automation.` (Filtered out)
- Replay with filter bypassed: `Gmail alert sent with title, 1-line reason, and listing URL.`

## Testing
- AI judged 5 live posts, all NO; manual review agreed.
- Email delivery tested by replaying the run with the filter temporarily removed.
- Fixed: missing AI connection and model.
- Not yet observed: a real YES match end to end.

## Limitations
Small test sample, one feed, max 5 posts per run, no error handler. New posts beyond the limit may be delayed.
