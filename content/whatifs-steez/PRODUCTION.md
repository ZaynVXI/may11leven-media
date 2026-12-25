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

## WhatIFs (YouTube @What_IF_Media1, TikTok @whatifs_tv, Instagram @whatif.tv_)

**Voice:** ElevenLabs "Alvin" (voice_id 3IiMCW5qjo1cwfL6MO6Q), model eleven_v4, one take. Third person, present tense, documentary campfire narrator. Short sentences. Last line whispered with an `[whispers]` tag (the tag used in the delivered Truce cut, tested). Alvin settings: stability 50, similarity 75 (Eleven's locked spec; the creative tool's defaults were used so far, set these explicitly from now on).

**Script:** 400 to 440 words. Cold open on date + place + strangest moment. Escalate in threes. An open loop every 10 to 15 seconds (the whatifs-storyteller skill's rule, used in every delivered script). End on the open question or a line that loops back.

**Length:** YouTube cut 2:50 to 2:58 (never over 3:00). TikTok cut about 2:58 to 3:00 (pauses scaled 1.6x).

**Visuals (the "normal style", Zayn approved):**
- About 20 unique stills per story, a new shot every 3 to 6 seconds; stills are reused with a different motion (push, pull, left, right) to keep cuts that fast. This is what the delivered cuts do. One per line where the script allows: ElevenLabs creative_generate_image, model gpt-image-2.5-sunburst, aspect 9:16, about 190 credits each. Prompt prefix: "Cinematic stylized 3D render, documentary mood, vertical 9:16, film grain, no text, no faces."
- 2 Kling clips on the key moments, where something must really move: creative_generate_video, kling-2.5-turbo, 5 s, 9:16, connect_from the still. About 2,100 credits each.
**Motion plan from January (Zayn approved):** 5 to 6 real-motion shots per WhatIFs story instead of 2, spread across tools so no single credit pool runs dry:
1. Canva video (engine h3max, 5 to 15 s) first, for the opening and the biggest moment, until its monthly AI limit is used (resets on the 1st; second account on the 21st).
2. Free Hugging Face spaces (LTX video) for 1 to 2 calmer shots, while the free run quota allows.
3. ElevenLabs Kling (about 2,100 credits per 5 s) for the 1 to 2 shots that must look best.
4. vidIQ video credits only as backup.
Check every balance before a build, and log the credits each story used on issue #50, so the next story is planned from what's left.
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

**Instagram WhatIF queue (@whatif.tv_):**
- One Reel a day in the evening slot (7:30 PM Europe/Vienna is the current pattern). Eleven manages the queue, scheduling and metrics. Zayn approves the exact video before it is scheduled.
- The caption is its own copy-and-paste block, written for Instagram only. Never joined with the YouTube or TikTok caption.
- Cover frame: the hook frame of the cut, with the face or strangest moment readable at grid size.
- Duplicate check before scheduling: the same story must not already be queued or live on @whatif.tv_ (check the scheduled list and the grid). Pick a free date instead of double-booking a slot.
- Removing a Reel from the grid after posting is Zayn's step, never Eleven's or Claude's.
- Early views run low on this account. That is known, and not a reason to change the format.

**TikTok WhatIF cut (@whatifs_tv):**
- About 3:00, same campfire narrator, third person present tense. Open on the strangest moment plus date and place. Label fact, legend and belief.
- Open loop every 15 to 20 seconds in the script. The YouTube rule above is 10 to 15; write the TikTok script to the tighter end where the story allows. Needs Zayn to pick one number for both.
- TikTok gets its own spoken hook line and its own comment-question ending. Never reuse the YouTube hook.
- End cards: TikTok shows @whatifs_tv. YouTube shows "Subscribe for the next story".
- Full-frame 9:16. Blurred fill never on TikTok.
- Captions are separate per platform, never joined. Drop a title and description with every finished video, per platform.
- The Alvin settings stay locked (stability 50, similarity 75). The whisper tag is still open: this guide says `[whispers]` (used in the delivered Truce cut), Eleven's locked spec says `[whispering]`. Test both on one short line before the next story and keep the one that works.

## Steez Visionz (YouTube UCC-xdF6u5iH4hgEG5_lHuuA, TikTok, Instagram)

**Lane:** celebrity and entertainment moments, sports culture, movies, music, gaming, anime and cartoons, memes. Real clip first, famous name in frame 1, verdict or hook in the first 2 seconds, comment question at the end.

**Voice:** ElevenLabs "Carter" (voice_id PsEYifg5ra2YMbPGwhb3), eleven_v4, default settings, for narration over clips.

**Build (`steez_build.py yt|ig`):**
- Hook: the real moment's own audio (e.g. "And the game award goes to... iShowSpeed!") over its video.
- Framing: full-frame 9:16 crop-fill is the default. A blurred fill behind a 16:9 source is allowed only for a hook of 4 seconds or less where the broadcast graphic must stay readable (as in the Speed cut), and never on TikTok.
- Middle: VO over the creator's own clips, 9:16 crops, clip audio at about -22 dB. Numbered labels (1/3, 2/3, 3/3) in Anton gold + white.
- Cut any VO line that is factually wrong.
- Captions as WhatIFs (YouTube Montserrat caps 3 words, Instagram Inter lowercase 2 words). Instagram gets a punchier grade and a different hook.
- Credit line at the bottom ("Clips: <source> / <creator> official").
- 20 to 35 s. Loudnorm -14.

**TikTok cut:** `steez_build.py` builds YouTube and Instagram only. A Steez TikTok cut is built by hand to the originality rule below (own first frame, punch-ins, Anton meme words on beats, white flashes, hard loop) until a `tt` mode is added.

**TikTok originality (most important):** TikTok flags "unoriginal, low-quality" at 0:00. Every TikTok cut needs our own first frame (title card or freeze with our joke), 3 to 4 of our own edits per 10 s, and an angle of ours. Never one continuous source scene.

## Running the pipeline (inputs and setup)

- Project folder: `vo.mp3` (ElevenLabs download), `vo.wav` made with `ffmpeg -i vo.mp3 -ac 1 -ar 16000 vo.wav`, stills as `a/a01.png` to `a/a20.png`, Kling clips as `k_*.mp4`.
- Word timings: `python3 -c "from faster_whisper import WhisperModel; import json,soundfile as sf; a,_=sf.read('vo.wav',dtype='float32'); seg,_=WhisperModel('small',compute_type='int8').transcribe(a,word_timestamps=True,language='en'); json.dump([[w.word.strip(),round(w.start,2),round(w.end,2)] for s in seg for w in s.words],open('w.json','w'))"`
- Depth model: Depth Anything V2 Small, ONNX export from Hugging Face (`onnx-community/depth-anything-v2-small`, Apache-2.0 for the Small model). Download `onnx/model.onnx` and change the path at the top of `depth.py` to where you saved it.
- Fonts: Anton (`AN` path at the top of each build script), Montserrat and Inter for the ASS captions (`fontsdir` in the ffmpeg call). Change the paths for your machine.
- Generation (ElevenLabs creative tools): create one flow first, then speech (voice and model above), images (gpt-image-2.5-sunburst, 9:16) and video (kling-2.5-turbo, 5 s, 9:16, connected to its still) in that flow. Before videos or batches of images, run with estimate_only and check the credit balance. If ElevenLabs or Canva is out of credits, stop and tell Zayn; never swap in another paid tool or a different look without his yes.

## Packaging (before any build)

- Package first: title, hook frame and the promise are written before the script.
- Each platform gets its own title and description block. Facts vs legend are labelled on screen where it matters.
- Add the platform's AI-content disclosure when a video shows realistic scenes that didn't happen.

## QA before delivery

- Duration inside the platform limit (WhatIFs YouTube under 3:00).
- A frame sheet of the whole cut, the first frame checked on its own, captions inside the safe zone (above the bottom UI).
- Steez: the name on screen matches the face on screen.
- Loudness measured, captions spell-checked against the script, and a duplicate check against what's already posted or queued.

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
