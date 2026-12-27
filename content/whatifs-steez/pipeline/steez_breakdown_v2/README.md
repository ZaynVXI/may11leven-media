# Steez Visionz news/breakdown Short — step by step (v2)

Templates that use this: GTA 6 "Lucia or Jason?" (posted) and GTA 6 achievement ban. Follow every step in order and the result matches them.

## 0. Pick the story (2 minutes)
- It must be **fresh**: under 7 days old. Flag anything older to Zayn first.
- It must be **funny or a debate** that people comment on, and fit the lane: GTA 6 / gaming / streamers / tech.
- **Fact-lock** it with 3+ sources. Never claim more than the sources say.

## 1. Script (Carter voice)
- 25–30 s, about 75–85 words. Short sentences.
- **Line 1 = the whole hook**: topic and stakes in one sentence ("GTA Six got people banned... for beating Chapter Two.").
- Beats: setup → how it happened → escalation → twist/contrast → resolution → **comment question** that loops back to the hook.
- Spell numbers for TTS ("Six", "Two", "two-day").
- One `[laughs]` tag at most, before the last line.
- **Voice:** ElevenLabs `eleven_v4`, voice Carter `PsEYifg5ra2YMbPGwhb3`, `generations_count: 1`, about 200–225 credits.
- **Word timings:** the ElevenLabs result's `media[0].words` has them. Save them as `vo_words.json` = `[[word,start,end],...]`, without `[tags]`.
- In captions, swap spoken numbers back to figures ("Six"→"6", "Two."→"2.").

## 2. Footage
- **Official sources only:** the publisher's TikTok/YouTube trailers, downloaded with `yt-dlp` (TikTok works).
- **Rotated Rockstar files** (16:9 inside 9:16) get fixed with `transpose=2,scale=1920:1080,crop=1920:1000:0:40` → `name_L.mp4`, then extract `name.wav`.
- **Frame sheet:** 1 frame per 1–2 s, labelled with its timestamp. Pick shots by **looking**: no black frames, no logos/rating cards, no half-faded lower thirds.
- **Credit line on screen:** "Clips: <publisher> - fan commentary".

## 3. Story cards (`gfx.py`): our own motion graphics = originality
- One card per beat that footage can't show: notification popup, settings toggle, red ban/stamp card, A vs B comparison, green "fixed" card.
- 1920x1000 canvas; content is shrunk to 1700 px wide and centred. **Each card must sit inside the centre ~1100 px**, or the 9:16 box crops it.
- Colour: dark slate, white Inter Bold, one accent per card (red = bad, green = good). Anton for the big words.
- No platform logos and no real people. Censor profanity (`T*** A**`).
- Each card animates in: slide, scale-stamp or toggle. Nothing static.
- Running `python3 gfx.py` writes `g_<name>_L.mp4` and a silent `g_<name>.wav`.

## 4. Shot list (`render_g.py`, list `S`)
- Each tuple is `(vo_start, file, src_a, src_b, zoom0, zoom1, focus_x, focus_y, ring)`.
- **Timing:** cut on the spoken word that starts each beat, so every 1–3 s brings a new picture.
- **Freeze:** set `a==b`. **Red ring:** `ring=(x,y,r,vo_time)`, used once on the key detail.
- **First frame:** shot 0 must move and match line 1.
- **The TikTok cut opens on a different frame** (`if tt:` branch) so it isn't the same video as YouTube.
- `VOL` = the VO length. `END` = VOL+1.4 (YouTube/IG) or VOL+1.9 (TikTok).
- Run `python3 render_g.py yt` and `python3 render_g.py tt`, then `cp shots_yt.json shots_ig.json`.

## 5. Compose (`compose_g.py`)
- **Hooks, different per platform:**
  - YouTube: ALL CAPS, white plus a gold sub-line.
  - TikTok: lowercase, a different angle.
  - IG: lowercase, a third angle.
  - The font size auto-fits; check it isn't cut off.
- **Labels `L`:** only on footage beats where the words add something. Cards already carry their own text.
- **Sound:**
  - Footage sound at -20 dB, -12 on the first and last shot.
  - A whoosh on every other cut and a boom at 0.
  - Add a boom on the big reveal and pops on card hits.
  - No music.
- **Captions:**
  - YouTube: Montserrat caps, 3 words, active word yellow.
  - TikTok/IG: Inter lowercase on a dark bar, 2 words, upcoming words dimmed.
- **Loudness:** `loudnorm I=-13` → measures about **-15.6 LUFS**. Check with `ebur128`.
- Run `python3 compose_g.py yt|tt|ig`.

## 6. QA before Zayn (every time)
- A contact sheet of all 3 cuts at about 12 times each. Check:
  - hook not cut off
  - cards fully inside the frame
  - no black frames
  - captions don't cover the picture
  - credit line present
- LUFS for all 3, and length 28–32 s.
- TikTok originality: our VO, our cards, our cuts all the way through. No raw repost segment longer than 2 s.
- Write a title + description (YouTube), a TikTok caption and an IG caption, each ending on the comment question.
- Instagram: Reels tab only.
- Put the sheets in `qa/<story>/`. **No MP4s in the repo** (it's public).
- **Zayn approves the exact cut. Zayn posts.**
