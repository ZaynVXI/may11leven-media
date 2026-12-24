# WhatIFs + Steez Visionz: production spec

Zayn's rule: Claude makes the WhatIFs and Steez Visionz content for now. When Claude's usage runs out, Eleven makes it in exactly this format and style. Both agents keep studying top creators and growth between runs (see "Learning loop").

The scripts in `pipeline/` are the ones that made the delivered Shorts (Christmas Truce, Witch's Shipwreck, Andes, Speed 3 awards, Lucia). Copy a script into the project folder, change the story-specific tables (pauses, shot list, labels, hooks) and run it.

## Shared rules (both lanes)

- No realistic AI video or images of real people. People appear only as silhouettes, from behind or with faces hidden.
- No voice cloning without the person's consent.
- Never bypass YouTube bot blocks. yt-dlp works for TikTok, Instagram, X and Twitch.
- Each platform gets its own cut (different hook text, caption style and pacing).
- Don't spend credits on full edits Zayn may reject: script and pitch first when unsure.
- No generic background music. Beds and SFX are synthesized in the build script.
- Zayn posts to YouTube and TikTok himself. Instagram goes through Metricool (Steez blogId 8227535) only when he asks, Reels tab only (showReelOnFeed false), never the grid.
- Times for Zayn in 12-hour format. Checked facts only; label legend as legend.

## WhatIFs (YouTube @whatif1-x2o, TikTok @whatifs_tv)

**Voice:** ElevenLabs "Alvin" (voice_id 3IiMCW5qjo1cwfL6MO6Q), model eleven_v4, one take. Third person, present tense, documentary campfire narrator. Short sentences. Last line whispered with an `[whispers]` tag.

**Script:** 400 to 440 words. Cold open on date + place + strangest moment. Escalate in threes. An open loop every 10 to 15 seconds. End on the open question or a line that loops back.

**Length:** YouTube cut 2:50 to 2:58 (never over 3:00). TikTok cut about 2:58 to 3:00 (pauses scaled 1.6x).

**Visuals (the "normal style", Zayn approved):**
- About 20 stills, one per line: ElevenLabs creative_generate_image, model gpt-image-2.5-sunburst, aspect 9:16, about 190 credits each. Prompt prefix: "Cinematic stylized 3D render, documentary mood, vertical 9:16, film grain, no text, no faces."
- 2 Kling clips on the key moments, where something must really move: creative_generate_video, kling-2.5-turbo, 5 s, 9:16, connect_from the still. About 2,100 credits each.
- Stills get depth parallax plus particles: `depth.py` (Depth Anything v2 small ONNX, 518 px input 'pixel_values') then `still.py img out dur mode particle [zoom]`, modes push/pull/left/right, particles snow/dust/ember/none, light flicker.
- Zayn dislikes "just still images", so every story needs its 2 real-motion shots. Canva video (engine h3max) is the best real motion when its monthly limit allows.

**Build (`whatifs_build.py yt|tt`):**
- Word timings from faster-whisper "small" int8. Feed a numpy array from a wav (the av backend fails on mp3 here).
- Pause table: beat pauses before key lines (0.4 to 0.8 s), placed in the silence between words; TikTok scales them by 1.6.
- Shot list S: (VO time, 'i' still or 'v' video, args). Cut on pauses.
- Audio mixed in numpy: VO, low drone bed (swells on the emotional section), wind or surf noise, distant booms or thunder on reveals. Loudnorm I=-12.5 measures about -16 LUFS integrated.
- Captions: YouTube = Montserrat caps, 3 words, yellow current word. TikTok = Inter lowercase, 2 words, dark box. Fix Whisper misreadings by hand.
- Anton drawtext hook for the first 3.3 s (YouTube white + gold, TikTok lowercase curiosity line) and place/date labels. Anton has no middle dot or en dash: use a plain hyphen.
- Check a frame sheet and loudness before delivering.

**Credits:** a full story costs about 9,000 ElevenLabs credits (voice about 1,200, 20 images 3,800, 2 Kling clips 4,200).

## Steez Visionz (YouTube UCC-xdF6u5iH4hgEG5_lHuuA, TikTok, Instagram)

**Lane:** celebrity and entertainment moments, sports culture, movies, music, gaming, anime and cartoons, memes. Real clip first, famous name in frame 1, verdict or hook in the first 2 seconds, comment question at the end.

**Voice:** ElevenLabs "Carter" (voice_id PsEYifg5ra2YMbPGwhb3) for narration over clips.

**Build (`steez_build.py yt|ig`):**
- Hook: the real moment's own audio (e.g. "And the game award goes to... iShowSpeed!") over its video. A 16:9 source sits over a blurred 9:16 fill.
- Middle: VO over the creator's own clips, 9:16 crops, clip audio at about -22 dB. Numbered labels (1/3, 2/3, 3/3) in Anton gold + white.
- Cut any VO line that is factually wrong.
- Captions as WhatIFs (YouTube Montserrat caps 3 words, Instagram Inter lowercase 2 words). Instagram gets a punchier grade and a different hook.
- Credit line at the bottom ("Clips: <source> / <creator> official").
- 20 to 35 s. Loudnorm -14.

**TikTok originality (most important):** TikTok flags "unoriginal, low-quality" at 0:00. Every TikTok cut needs our own first frame (title card or freeze with our joke), 3 to 4 of our own edits per 10 s, and an angle of ours. Never one continuous source scene.

## Who does what (saves Claude usage, Zayn approved)

- **Eleven:** daily Steez trend scout (shortlist with links, numbers, angle and hook, posted on issue #50), WhatIFs story picks, fact checks and scripts (400 to 440 words plus a shot list), captions and titles.
- **Claude:** voice, images, Kling clips, the edit and every platform cut, built from Eleven's script or shortlist.
- Each reviews the other: Claude checks the research before building, Eleven checks the cut before Zayn sees it.

## Handover

When Claude's usage runs out, Eleven:
1. Reads this file, the growth playbook notes in issue #50, and the story bank.
2. Uses the same voices, models, scripts and caption styles above.
3. Posts the cuts to Zayn for approval. Nothing goes out without his yes on the exact video.
4. Notes on issue #50 what it made, so Claude picks up the thread when it is back.

## Learning loop (both agents)

- Study 3 to 5 top creators per run in our two lanes (story/history channels for WhatIFs; entertainment, meme and clip pages for Steez). Find their outliers (3x their median views) and break down hook, first frame, length, cut rhythm, captions, ending, title and posting time.
- Turn patterns seen in 2 or more creators into testable rules. Run one experiment at a time.
- Track our numbers weekly: viewed vs swiped (aim 70%+), average view duration, subscribers per 1,000 views, shares and saves.
- Share each run's top lesson on issue #50 so both agents learn from it, and push the monetization goals: YouTube Partner Program (1,000 subscribers plus 4,000 watch hours or 10M Shorts views in 90 days; check YouTube's current thresholds, they may rise in 2027) and TikTok Creator Rewards (original videos over 1 minute, 10k followers, 100k views in 30 days).
