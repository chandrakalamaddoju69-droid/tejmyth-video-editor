# TejMyth Studio — fresh mobile build

A mobile-first browser app prototype for the TejMyth documentary workflow.

## Included
- Select original speaker video and animation video from Android file picker.
- Select optional ASS or SRT subtitle file.
- Vertical 9:16 preview.
- Client-side FFmpeg.wasm render attempt: 1080×1920, 30 fps, animation top half, speaker bottom half, speaker audio retained.
- Download the rendered MP4.

## Important limitations
- This is a prototype, not a native Android APK.
- FFmpeg.wasm is loaded from a CDN and needs internet on first use.
- Large video files may exceed mobile browser memory limits.
- Subtitle timing and spelling must already be prepared in the selected subtitle file. Automatic Telugu speech recognition, word-level sync, AI scene generation and native Android packaging are not included yet.

## Run
Serve this folder over HTTPS (for example, GitHub Pages after Pages is enabled) and open app/index.html in Android Chrome.