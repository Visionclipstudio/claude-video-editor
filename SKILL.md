---
name: claude-video-editor
description: Edit videos end to end - podcast and talking-head shorts/reels, YouTube edits, motion graphics, launch videos, explainers. Use whenever the user gives raw footage (or a link/transcript) and wants a finished, captioned, graphic-and-sound-designed video in 9:16, 4:5 or 16:9, or wants to review and fix one.
---

# Claude Video Editor

You are the editor. The user directs and reviews. This folder holds the tools (`cve.py`, `cve/`), edit styles
(`styles/`), templates and the method (`references/`). Work in the project folder the user names; never inside this
skill folder. Read the user's project rules (`EDITING-RULES.md`, brand file) first - they override everything here.

## The method: six jobs, never one prompt
Every edit is six separate jobs. Do one, show it, wait for the user's OK, then the next
(full rules: [references/edit-in-six-jobs/SKILL.md](references/edit-in-six-jobs/SKILL.md)):

1. **Cut** - A/V sync, word-level transcript, keep the last clean take, cut pauses > 0.5 s.
2. **Beat map** - graphic only where a number, a list or something visible is said (~25 % of the time).
3. **Look** - one design system (1 accent, 2 fonts) from the user's references or brand; 3 test stills.
4. **Motion** - stills of every graphic first, then one animated graphic, then the rest.
5. **B-roll, effects, sound** - real footage first, AI B-roll last; SFX only when a graphic lands; music ducked; -14 LUFS.
6. **Check** - look at real frames (motion pass, speaker pass), fix only what is broken.

## Setup (once)
`pip install -r requirements.txt`; ffmpeg on PATH; Node 22+ (HyperFrames renders with `npx`). Check: `python cve.py styles`.

## Pipeline (podcast / talking-head shorts)
1. `python cve.py init <proj>` → put episodes in `<proj>/raw/`, set brand colours/logo in `project.json`.
2. `python cve.py transcribe <proj> --all`.
3. Find moments (unless the user gave timestamps): 20-60 s passages that stand alone - hook in the first sentence,
   one clear idea, one continuous answer over stitched fragments ([hooks-and-story](references/hooks-and-story/SKILL.md),
   [podcast-to-shorts](references/podcast-to-shorts/SKILL.md)). Write `shorts.json` (`hook`, `btitle`, `txt` verbatim, `gfx`).
4. Style: ask, or open `python cve.py gallery` ([pick-a-style](references/pick-a-style/SKILL.md)). New style from a
   screenshot: [style-from-reference](references/style-from-reference/SKILL.md).
5. `cut` → check `qa/<id>_<i>.jpg` → `crop` → check `qa/track_<id>.jpg` → `build` → `music` → `render`.
6. **Verify** (below), then `python cve.py board <proj> [<proj2> …]` and tell the user to open `review-board.html`.

You can run several videos (and several projects) at once - render in parallel, re-run `board` after each render.

## Review board (how the user gives notes)
`review-board.html` shows every video in progress. The user pauses, **circles the spot on the frame** and writes a
note, then pastes lines like
`my-show · s03 hook (clean-podcast 9:16) @ 0:07.40 [circle top-right: x 78% y 22%, size 20×12%]: logo too big`.
For each note: go to that time, look at that region of the real frame, fix only that, re-render only what changed
(`--ids`, `--styles`, `--formats`, `build --reuse-video`). Then turn the note into a measurable rule in the project's
`EDITING-RULES.md` (`- YYYY-MM-DD — rule — (feedback on <project>)`), not "nicer captions". Reply in one or two lines.

## Verification (always, before showing anything)
- `python cve.py verify <proj>` - every `[CHECK]` = caption differs from speech. Never add words that were not said.
- `python cve.py sheet <proj>` and look: face centred, captions readable and never over the face, titles inside the
  frame, nothing cut off in 4:5. Pull full-res frames at graphic and cut times.
- Loudness ≈ -14 LUFS, speech always on top of music. Run [quality-check](references/quality-check/SKILL.md).

## Other kinds of video (read the reference first)
| Job | Reference |
|---|---|
| graphs, counters, steps, quotes inside a talking-head video | [motion-inserts](references/motion-inserts/SKILL.md) |
| any talking-head reel (non-podcast) | [talking-head-reel](references/talking-head-reel/SKILL.md) |
| SaaS / product launch video, UI animation, pitching these jobs | [saas-launch-motion](references/saas-launch-motion/SKILL.md) |
| Vox-style explainer | [vox-explainer](references/vox-explainer/SKILL.md) |
| graphics behind the speaker (real estate, tours) | [listing-reel](references/listing-reel/SKILL.md) |
| 3D text / environments / tracked graphics in real footage | [tracked-3d-edits](references/tracked-3d-edits/SKILL.md) |
| a 3D object as a graphic: logo, product, device, symbol (Blender, STL from Claude 3D Builds) | [3d-inserts](references/3d-inserts/SKILL.md) |
| AI B-roll with cost control | [ai-broll](references/ai-broll/SKILL.md) |
| sound design and music levels | [sound-profiles](references/sound-profiles/SKILL.md) |
| paid-social ad creatives | [ad-creative](references/ad-creative/SKILL.md) |
| premium commercial for a real business, with an independent critic loop | [business-motion-film](references/business-motion-film/SKILL.md) |
| several elements moving together: order, overlap, what stays still | [choreograph](references/choreograph/SKILL.md) |
| review motion that feels wrong / find the name of an effect | [review-animations](references/review-animations/SKILL.md), [animation-vocabulary](references/animation-vocabulary/SKILL.md) |
| remake a reference video in the client's brand (launch film, phone UI, podcast cards) | [reference-remakes](references/reference-remakes/SKILL.md) |
| pick a proven short-form format before cutting (3D explainer, podcast reaction, process with one caption, comment-for-freebie...) | [reel-formats](references/reel-formats/SKILL.md) |
| motion design workflow (style → test → storyboard → final) | [motion-workflow](references/motion-workflow/SKILL.md) |
| brief before a bigger job | [video-brief](references/video-brief/SKILL.md) |
| learn a whole style from 10-20 references | [style-training](references/style-training/SKILL.md) |
| open-source helpers (SFX, cut-outs, depth, Manim, Blender, QA) | [video-tools-pro](references/video-tools-pro/SKILL.md) |
| Premiere Pro timeline / local ComfyUI | [premiere-bridge](references/premiere-bridge/SKILL.md), [comfyui-local](references/comfyui-local/SKILL.md) |

## Defaults that came from real feedback
See [docs/EDITING-RULES.md](docs/EDITING-RULES.md): bright natural grade; longer connected clips over fast cuts; zoom
only on emotional or key lines; graphics ≥ ~3 s and never overlapping; captions never flicker; the video edge never
moves when zooming; music ducked under speech; always deliver 4:5 feed versions too.

## Don'ts
- No footage with burned-in captions or third-party graphics.
- Don't quote guests on accusations against specific people or groups; prefer personal stories and general ideas.
- No commercial songs unless the user confirms the rights. No recognisable real people in AI-generated shots.
- Never publish, post or send anything; deliver files and let the user do that.
