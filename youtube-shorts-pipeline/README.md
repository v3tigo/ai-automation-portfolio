# YouTube Shorts Pipeline (prototype)

## Problem
Producing short explainer videos by hand (voice, visuals, captions, editing) is slow.

## Workflow
```mermaid
flowchart LR
A[Script form] --> B[Render: voice, captions, video] --> C{Human review}
C -->|approve| D[outputs/approved]
C -->|reject| E[outputs/rejected]
```
Every decision is logged to `outputs/log.csv`.

## Stack
n8n (self-hosted), Python, Kokoro TTS, Pillow, FFmpeg. No API keys.

## Setup (Windows)
1. Install Node.js 24, Python 3.12 and FFmpeg.
2. Put `pipeline.py` and `visuals.py` in `C:/youtube`.
3. `py -3.12 -m pip install kokoro-onnx soundfile pillow numpy`
4. PowerShell: `$env:NODES_EXCLUDE="[]"; n8n start`
5. In n8n, import `workflow.json`, then publish it.
6. Open the Script Form URL, paste a script, wait for the review page.

Voice model files download automatically on first run.

## Script format
One caption per line, optionally `scene|caption`. Scenes: throat, clock, alarm, bp_down, bp_up, pen, three, open, warn, call. Maximum 150 words.

## Environment variables
`NODES_EXCLUDE="[]"` enables the Execute Command node. Run n8n on localhost only.

## Test results
Tested on Linux with n8n 2.49.9 and Node 24: approve and reject paths moved files and logged correctly; a 200-word script stopped with an error and produced no video; a script containing quotes and `$(...)` rendered without breaking the command.

Not tested: Windows.

## Demo
Not yet uploaded.

## Limitations
- You write or paste the script; no trend research or AI writing yet.
- No automated fact check, upload, comment replies or analytics.
- Errors appear in the n8n execution log, with no alert.
- n8n can still list a finished run as waiting.
- Animations are basic placeholders (see `visuals.py`).
- `make_video.py` is the earlier single-script prototype.
- Educational content, not medical advice.
