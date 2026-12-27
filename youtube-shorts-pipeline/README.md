# YouTube Shorts Pipeline (prototype)

## Problem
Producing short explainer videos by hand (voice, visuals, captions, editing) is slow.

## What works now
`make_video.py` turns a fixed script into a 1080x1920 captioned video with an AI voice (Kokoro) and code-drawn animation, using Pillow and FFmpeg.

## Setup
1. Python 3.12 and FFmpeg.
2. `pip install kokoro-onnx soundfile pillow numpy`
3. Place `kokoro-v1.0.onnx` and `voices-v1.0.bin` (kokoro-onnx releases, `model-files-v1.0`) and `Poppins-Bold.ttf` beside the script.
4. `python make_video.py`

No API keys are required.

## Test results
One successful render on Linux: 28.9 s video, about 1.9 MB. Still frames were checked visually; audio was not reviewed by ear. Not yet tested on Windows.

## Demo
Not yet uploaded.

## Limitations
- Script and scenes are hard-coded.
- No n8n workflow, automated fact check, approval step or upload yet.
- Simple shape animation only.
- Educational content, not medical advice.

## Next
Script input file, n8n orchestration, human approval gate.
