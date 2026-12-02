---
name: video-tools-pro
description: Use when an edit needs something beyond the HyperFrames/ffmpeg pipeline - rough cut of raw takes, SFX, better cut-outs, depth parallax from a photo, object tracking, Manim diagrams, 3D, launch films, render QA, or reverse-engineering a reference video's style.
---

# Video tools pro

Open-source tools for editing with Claude, picked from 100+ tested ones. Your editing rules and brand files win; a tool never decides the style. Render stays HyperFrames + ffmpeg; these tools make PARTS (cut, mask, sound, layer, shot).

## Ground rules
- Graphics never over the face. -14 LUFS, speech always above music/SFX.
- Install ONLY from the official repos below (fake copies exist, especially of Blender MCP). Check owner and stars first.
- Windows: `git clone` from `cmd` if npx/PowerShell policy or SSL blocks; Python packages with `pip install`.
- Try every new tool on a 5-10 s excerpt before a real project.

## Which tool when

| Need | Tool | Official repo |
|---|---|---|
| Rough cut from many takes | video-use | github.com/browser-use/video-use |
| Sound effects + listening to a mix | earshot | github.com/Leonxlnx/earshot |
| Analyse a reference video | rea-video | github.com/juneyaooo/rea-video |
| Precise person cut-out | BiRefNet | github.com/ZhengPeng7/BiRefNet |
| Track an object/hand through a shot | SAM 2 | github.com/facebookresearch/sam2 |
| 2.5D camera move from ONE photo | Depth Anything V2 | github.com/DepthAnything/Depth-Anything-V2 |
| Diagrams timed to speech | Manim | github.com/ManimCommunity/manim |
| 3D scene, logo, physics | Blender MCP | github.com/ahujasid/blender-mcp |
| Launch film with score + click-on-frame studio | huashu-motion | github.com/alchaincyf/huashu-motion |
| Video QA (hook text size/contrast, flashes, freezes, loudness, contact sheets) | video-director | github.com/win4r/video-director |
| Narrated explainer (English, local voice) | explainroo | github.com/vincentsch/explainroo (`npx --yes explainroo docs`) |

## Notes per tool
- **video-use**: for long raw recordings (1 h → 10 min V1); needs an ElevenLabs key (user puts it in `.env`). Keep: 30 ms fade at every cut, cuts on word/silence boundaries, self-review of every cut. Don't keep its default captions/grade.
- **earshot**: `pip install "earshot @ git+https://github.com/Leonxlnx/earshot"` (NOT `pip install earshot` - a different PyPI package). MCP: `uv tool install "earshot[mcp] @ git+…"` then `claude mcp add earshot --scope user -- earshot mcp`. Sounds are rendered by code (no licensing issues). ~1 effect per 2-3 s max, each tied to a visible event, started `attack` seconds early; SFX ≥ 8 dB under speech; one master pass -14 LUFS, TP ≤ -1 dBTP.
- **rea-video**: turn its output into MEASURABLE rules (shot length in s, graphics per minute, caption position/size, hex colours, transition types). Never copy someone else's graphics, logos or music.
- **BiRefNet**: easiest through rembg: `rembg i -m birefnet-portrait in.jpg out.png`. Feather the edge 1-2 px; check hair and fingers.
- **SAM 2**: one point on the first frame → mask through the shot; check frames at 25/50/75 %.
- **Depth Anything V2**: use the **Small** model (Apache-2.0); Base/Large are non-commercial. Move 3-6 s, background ≤ 3-4 % of width.
- **Manim**: brand colours and fonts (never the default math look); export with transparent background (`-t`); steps on word timestamps.
- **huashu-motion**: Windows - call `node <clone>/cli/om.js` (or a small `om.cmd` wrapper). `om doctor` checks Node, FFmpeg, Chrome.
- **video-director**: run `scripts/qa_video.py` on every motion render before showing it.

## Before delivery
1. Three full-res frames for every new layer.
2. Loudness -14 LUFS ±1, speech clear, no pops.
3. Every model/sound licensed for commercial use.
4. New rule from feedback into the editing rules.

Source: Christian Peverelli, "I Tried 100+ Claude Editing Tools", plus own tests.
