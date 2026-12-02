---
name: edit-in-six-jobs
description: Use for any talking-head, podcast or reel edit. An edit is six separate jobs (cut, beat map, look, motion, B-roll/effects/sound, check), each approved before the next - never one "edit my video" prompt.
---

# Edit in six jobs

"Cut my mistakes, add graphics, add sound, make it look good" in one prompt is six jobs at once. The result looks cheap and you cannot tell which job went wrong. Do one job at a time; after each job STOP and wait for the user's OK before building on it. Client rules (brand file, editing rules) win on style.

## 1. Cut
- First align picture and sound (A/V sync) - cameras often lag the audio; check lips before cutting.
- Word-level transcript (Whisper: start time of every word).
- Find mistakes, retakes (same line said again) and pauses > 0.5 s. Keep the LAST clean take of each line, cut the rest (ffmpeg, 30 ms audio fade at every cut).
- Never overwrite the original - the cut is a new file.
- One wrong line (e.g. a changed price) → record only that line and swap it in.

## 2. Beat map (where graphics go)
- Split the cut into beats; for each: face only / small graphic / full-screen graphic + the reason.
- A beat gets a graphic ONLY if the speaker says a number, a list, or something the viewer can picture. Everything else stays on the face.
- Target: graphics on screen ~25 % of the time. Fewer graphics = more premium.
- Every number on screen must match the spoken one ("three steps" = three boxes, not six).

## 3. Look (design system)
- 2-4 reference screenshots → describe colours, fonts and mood FIRST; the user corrects the description.
- Save it as the design system (one file every graphic reads): 1 accent colour, 2 fonts, spacing.
- 3 test stills on real frames: a title, a big number, a list of three. One note at a time.
- Never hand-fix a graphic: change the design system, rebuild.

## 4. Motion
- First a STILL of every graphic on its real frame with the spoken words under it (= storyboard). Check: nothing covers the face, no text off the edge. Animate only after OK.
- 2-4 reference clips of motion → write the motion into the design system. Default: one fade or small slide, just BEFORE the word it belongs to. No fast bouncy motion.
- Build ONE graphic, check it, then the rest (parallel sub-agents are fine).
- Graphics library: before building, look in the library and adapt what fits; every new graphic goes into the library.

## 5. B-roll, effects, sound
- B-roll for every line that names something visible. Order: real footage / stock → screen recording of the real page (slow scroll, zoom, labelled box) → AI clip (list + cost first, then one test). 1-2 AI clips per video, not one per line.
- Ask for effects by feel ("big text on the wall behind me", "three cards fly out from behind me, one per word", "captions only on keywords", "the number rolls up").
- Sound: clean the voice → soft SFX only when a graphic arrives, silence otherwise → music ducked under speech → final loudness -14 LUFS. If you notice an SFX while someone talks, it is too loud.

## 6. Check (look at the video)
- Never answer "looks good" without looking at frames.
- Two passes: (a) motion - a graphic plays twice, leaves too fast, text arrives after the word was said; (b) speaker - graphic over the face, a word said twice, lips out of sync.
- Fix only the broken part; leave the rest identical.
- Audio cannot be judged from frames → the user listens once on headphones.

## Feedback loop
"Fix it and update the rule": every note from the user becomes a measurable rule in the editing rules (`- YYYY-MM-DD — rule — (feedback on <project>)`) so the mistake does not return.

## Scripts, not prompts
What is identical every time (ffmpeg cut, A/V sync, transcript, loudness) becomes a script (few tokens). Choosing the take = Claude. Whether the look is premium = the user.

Source: Duncan Rogoff, "Give Me 19 Minutes and I'll Make You Disgustingly Good at Video Editing with Claude".
