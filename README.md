# TejMyth Telugu Documentary Editor

A Python + FFmpeg starter for the fixed TejMyth 9:16 documentary layout.

## Fixed layout
- Output: 1080x1920, 30 fps
- Top 1080x960: 2D animation
- Centre boundary (x=540, y=960): one-line Telugu subtitle
- Bottom 1080x960: original talking video
- Original speaker audio retained

## Current version
This repository provides the deterministic compositor. It combines a prepared animation reel, original speaker footage and timed Telugu ASS subtitles. It does not yet generate animation or understand Telugu narration automatically. Those are separate future modules; no unrelated stock footage is inserted automatically.

## Requirements
- Python 3.10+
- FFmpeg and ffprobe on PATH
- A Telugu font such as Noto Sans Telugu

## Run
    python tejmyth_editor.py --speaker input/talking.mp4 --animation input/animation_reel.mp4 --subtitles input/telugu_subtitles.ass --output output/tejmyth_final.mp4

Omit --subtitles if captions are not ready.

## Subtitle rule
Create short sequential ASS Dialogue events. Each event must contain one single line only. The renderer rejects explicit line breaks. Example event:

    Dialogue: 0,0:00:01.20,0:00:03.40,Telugu,,0,0,0,,భూమి వస్తువులను తనవైపు ఆకర్షిస్తుంది

Use centre alignment in the ASS style so the text sits over the split boundary.

## Folder structure
- tejmyth_editor.py — FFmpeg split-screen renderer
- input/ — source video, animation reel, subtitles
- output/ — final MP4

## Roadmap
1. Word-timed Telugu transcription.
2. Narration-to-scene storyboard JSON.
3. Animation shot generation/import workflow.
4. Subtitle timing and spelling review.
5. Automated final QA for layout, duration and audio.
