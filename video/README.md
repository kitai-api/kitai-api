# Demo video

The 60-second demo in `../assets/demo.mp4` is generated locally from `index.html`. No stock footage, no third-party music.

## Rebuild

```bash
npm install
npx playwright install chromium

# 1. Soundtrack: 60 s, 48 kHz stereo, synthesized with the standard library.
python3 audio.py

# 2. Record the page at 1920x1080. Playwright writes a WebM file to out/.
node record.mjs

# 3. Trim the 1.2 s lead-in, add the soundtrack and encode H.264.
ffmpeg -ss 1.2 -i out/*.webm -i audio.wav -t 60 \
  -map 0:v -map 1:a -r 25 \
  -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p \
  -profile:v high -level 4.2 -movflags +faststart \
  -vf "fade=t=out:st=59.4:d=0.6" \
  -af "volume=-3dB" -c:a aac -b:a 192k -shortest \
  ../assets/demo.mp4
```

`shots.mjs` saves stills of individual scenes for review.

The page uses the same palette and seal as the site: red `#e60000`, gold `#c8a24a`, cream `#f6e7bd`.
