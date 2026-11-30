# API Reference - Defending Against Deepfake Social Engineering

## Verify a suspicious call

```text
1. Hang up and call back the known number from the corporate directory.
2. Ask a question only the real person would answer.
3. Request a video call with a pre-agreed challenge phrase.
4. Escalate to the security team before any action.
```

## Detection signals

| Signal | Meaning |
|---|---|
| Lip sync mismatch | Video deepfake |
| Unnatural blinking rate | Face swap |
| Flat prosody | Voice clone |
| No background noise | Synthesized audio |
| Audio-video desync | Reenactment deepfake |

## Technical verification

```bash
# Check metadata
exiftool suspicious.mp4 | grep -E 'CreateDate|Software|Encoder'

# Frame-level analysis with ffmpeg
ffmpeg -i suspicious.mp4 -vf "select='gt(scene,0.3)'" -vsync vfr frames/%04d.png
```
