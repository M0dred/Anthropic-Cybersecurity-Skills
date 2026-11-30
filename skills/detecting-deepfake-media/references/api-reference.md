# API Reference - Detecting Deepfake Media

## Automated detection

```bash
# Deepfake detection models (example: DeepFake-o-meter or Sensity API)
curl -sS -X POST "https://api.sensity.ai/v1/detect"   -H "Authorization: Bearer $SENSITY_KEY"   -F "media=@suspicious.mp4"

# Open-source: FaceForensics++ detector
python3 detect.py --input suspicious.mp4 --model xception
```

## Forensic analysis

```bash
# Metadata
exiftool suspicious.mp4

# Frame extraction for manual review
ffmpeg -i suspicious.mp4 -vf fps=2 frames/%04d.png

# Error level analysis (ELA) on frames
python3 -c "
from PIL import Image, ImageChops
im = Image.open('frames/0001.png').convert('RGB')
ela = ImageChops.difference(im, im.resize(im.size))
ela.save('ela.png')
"
```

## Audio analysis

```bash
ffmpeg -i suspicious.mp4 -vn -ac 1 audio.wav
python3 -c "
import librosa, numpy as np
y, sr = librosa.load('audio.wav')
print('duration', len(y)/sr, 'rms', np.sqrt(np.mean(y**2)))
"
```
