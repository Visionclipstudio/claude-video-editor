# claude-video-editor

**One Claude skill that edits your videos end to end.** Drop it into your skills folder, give Claude raw footage, and
it cuts, captions, designs the graphics, adds B-roll and sound, checks its own work and hands you finished files in
9:16, 4:5 and 16:9 - podcast shorts, talking-head reels, YouTube edits, launch videos and explainers.

You keep the taste and the final OK: a **review board** shows every video Claude is working on, you circle a spot on
the frame, write a note, paste it back - and Claude fixes exactly that, then turns your note into a rule so the same
mistake never comes back.

## Install

```bash
git clone https://github.com/Visionclipstudio/claude-video-editor ~/.claude/skills/claude-video-editor
pip install -r ~/.claude/skills/claude-video-editor/requirements.txt
```
Needs **ffmpeg** on PATH and **Node 22+** (graphics render with [HyperFrames](https://github.com/heygen-com/hyperframes) via `npx`).
Windows: clone into `%USERPROFILE%\.claude\skills\claude-video-editor`.

Then just ask Claude: *"Edit these episodes in raw/ into 10 shorts"*, *"Make a 30 s launch video for my app"*,
*"Turn this clip into a Vox-style explainer"*. The skill ([`SKILL.md`](SKILL.md)) takes it from there.

## How it works: six jobs, never one prompt

"Cut my mistakes, add graphics, add sound, make it look good" in one prompt is six jobs at once - the result looks
cheap and you can't tell which job failed. Claude does them one by one and stops for your OK after each:

| | Job | What happens |
|---|---|---|
| 1 | **Cut** | A/V sync, word-level transcript (Whisper), keeps the last clean take, removes pauses |
| 2 | **Beat map** | a graphic only where a number, a list or something visible is said (~25 % of the time) |
| 3 | **Look** | one design system from your references/brand, three test stills first |
| 4 | **Motion** | stills of every graphic → one animated → the rest (HyperFrames + GSAP) |
| 5 | **B-roll, effects, sound** | real footage first, AI B-roll last, SFX only on graphics, music ducked, -14 LUFS |
| 6 | **Check** | Claude looks at real frames (motion pass, speaker pass) and fixes only what is broken |

## Review board

```bash
python cve.py board my-show other-show     # -> review-board.html
```
Every video in progress, across projects, in one page. Pause, **drag a circle** on the frame, write what to change.
"Copy all for Claude" gives lines like:

```
my-show · s03 hook (clean-podcast 9:16) @ 0:07.40 [circle top-right: x 78% y 22%, size 20×12%]: logo too big
```
Claude renders several videos at once; tick auto-refresh and new versions appear as they finish. Notes stay in your browser.

## Styles

Every edit style is a folder in [`styles/`](styles/) with a preview, a description and its own template.
`python cve.py gallery` opens a picker, or ask Claude *"show me the styles"*.

| | Style | Looks like | Best for |
|---|---|---|---|
| <img src="styles/clean-podcast/preview.jpg" width="150"> | **Clean Podcast** `clean-podcast` | calm bands in your colours, two-line hook, face-tracked panel, karaoke captions, lower-half cards | interview podcasts, advice |
| <img src="styles/cinema-bars/preview.jpg" width="150"> | **Cinema Bars** `cinema-bars` | black bars, one-line title with accent words, 4:3 video with slow push-in, clean white captions | emotional or thoughtful moments, quotes |
| <img src="styles/cinema-bars-fullframe/preview.jpg" width="150"> | **Cinema Bars + Full-frame Graphics** `cinema-bars-fullframe` | Cinema Bars plus big kinetic graphics over the blurred shot | compilations, key numbers and named ideas |
| <img src="styles/one-word/preview.jpg" width="150"> | **One Word** `one-word` | dark letterbox, one huge word at a time with a moving texture | punchy statements |
| <img src="styles/one-word-minimal/preview.jpg" width="150"> | **One Word Minimal** `one-word-minimal` | dark letterbox, one small clean white word at a time | calm, emotional talks |
| <img src="styles/mono-emphasis/preview.jpg" width="150"> | **Mono Emphasis** `mono-emphasis` | black & white shot, short phrases, the key word big and heavy | expert interviews, advice with numbers |
| <img src="styles/sepia-hype/preview.jpg" width="150"> | **Sepia Hype** `sepia-hype` | warm sepia film grade, grain, light leak, bold word pops | sports and hype edits cut to a beat |
| <img src="styles/editorial-depth/preview.jpg" width="150"> | **Editorial Depth** `editorial-depth` | speaker cut out, magazine typography behind and in front of the head | wisdom / philosophy clips, premium channels |

Every style renders 9:16 and, where supported, 4:5 (1080×1350) - feeds crop 9:16 to 4:5 and hide titles and logos.
**Your own style:** send Claude a screenshot of an edit you like; it builds a new style folder and iterates.

## What's inside

| Path | |
|---|---|
| [`SKILL.md`](SKILL.md) | the skill Claude reads: method, pipeline, review loop, when to read which reference |
| [`references/`](references/) | deeper playbooks: six jobs, hooks, motion inserts, launch videos, Vox explainers, listing reels, tracked 3D edits, AI B-roll, sound profiles, quality check, style training… |
| `cve.py`, [`cve/`](cve/) | the pipeline: `init`, `transcribe`, `cut`, `crop`, `build`, `music`, `render`, `verify`, `sheet`, `board`, `gallery`, `plan` |
| [`styles/`](styles/), [`templates/`](templates/) | edit styles and page templates |
| [`docs/`](docs/) | editing rules from real feedback, workflow |
| [`tools/`](tools/) | helpers (style previews, HTML render, transcript viewer) |

## Quick start (podcast shorts by hand)

```bash
python cve.py init my-show            # then put episodes into my-show/raw/
python cve.py transcribe my-show --all
# describe the shorts in my-show/shorts.json (or ask Claude to find the moments)
python cve.py all my-show             # cut, crop, build, music, render
python cve.py verify my-show && python cve.py board my-show
```
See [`examples/`](examples/) for `project.json` and `shorts.json`.

## Notes on content and licences
Code: MIT. Some references come from other authors, see [THIRD-PARTY.md](THIRD-PARTY.md). Use only footage, music and fonts you have the rights to; no burned-in captions or third-party graphics in
sources; no recognisable real people in AI-generated shots. Third-party tools listed in
[`references/video-tools-pro`](references/video-tools-pro/SKILL.md) keep their own licences.
