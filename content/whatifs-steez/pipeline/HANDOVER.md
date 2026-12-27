# Handover: how Eleven builds in the same style when Claude is out of credits

These are the exact scripts behind the two approved builds. Run them in the same order and the result matches.

## WhatIFs story (template: Caught Ep.1, BTK) → `whatifs_btk/`
1. **Script:** a fact-locked, humanized script (`script.txt`, about 400 words, numbers spelled out for TTS).
2. **Voice:** ElevenLabs `eleven_v4`, voice Alvin `3IiMCW5qjo1cwfL6MO6Q`, 1 take. Get word timings with faster-whisper on **16 kHz mono** audio.
3. **Images:** about 16 × `gpt-image-2.5-sunburst`, 9:16. Style prefix: "Cinematic stylized 3D render, moody documentary lighting, film grain, vertical", plus no faces of real killers and no text.
4. **Motion:**
   - 2 × `kling-2.5-turbo` 5 s clips on the key objects, started from the image node.
   - 1–2 free LTX clips (`ltx_run.py` image prompt) for atmosphere.
   - `ui.py` renders the evidence-reveal screen animations.
   - `still.py` adds parallax, particles and FX (`police`, `flash`, `crt`, `lamp`, `helix`, `candle`) to every remaining still.
5. **Build:** `depth.py`, then `python3 build.py yt|tt|ig`. That handles:
   - the pause table
   - the shot list
   - the audio bed, booms, clicks and beeps
   - ASS captions (YouTube: Montserrat caps, 3 words; TikTok/IG: Inter lowercase, 2 words)
   - labels (victim names as spoken)
   - a different hook and ending per platform
6. **QA pack:** contact sheets, captions and loudness go into `qa/<story>/` before Zayn sees anything.

## Steez news/breakdown Short (templates: GTA 6 Lucia/Jason, GTA 6 achievement ban) → `steez_breakdown_v2/README.md`
Full step-by-step lives in that README. Use v2 for all new Steez Shorts.

## Steez breakdown (older template: Zelda v2) → `steez_breakdown/`
1. **Source:** the official trailer or clip, with the letterbox crop worked out.
2. **Voice:** Carter `PsEYifg5ra2YMbPGwhb3`. The script opens on a loop and pays it off at the end.
3. **Render:** `render.py yt|tt` makes the punch-zoom picture over a blurred fill, with freeze, red ring and arrow per detail.
4. **Compose:** `compose.py yt|ig|tt` adds labels, active-word captions, whooshes, pops and loudnorm.
5. **Rules:** no brand tag on screen, and a footage credit line.

## Rules that never change
- Victims first, no gore, never a killer's face.
- Separate cut per platform.
- No generic music, no AI-sounding writing.
- TikTok originality check on every cut.
- Instagram Reels go to the Reels tab only.
- Nothing posts without Zayn approving the exact cut.
- The HF token lives only in `~/.hf_token`. Never commit it.
