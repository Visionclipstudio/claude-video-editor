---
name: tracked-3d-edits
description: Use when real footage needs MrBeast/Beast Games style 3D elements - 3D text tracked into the shot, a 3D environment built around a (drone) clip, or graphics (X, ring, label) tracked to a moving person or object - built in Blender with real camera tracking and per-frame masks, not AI-generated frames.
---

# 3D tracked edits (Blender)

Three types:
1. **3D text in space** - e.g. "17 MILLION" floating above a boat, moving with the camera.
2. **3D environment around footage** - e.g. a digital cube in four quadrants around a tree shot from a drone.
3. **Graphics tracked to a subject** - e.g. a red X on the chest + a rotating "ELIMINATED" ring around a runner, the runner masked in front.

## Inputs (ask if missing)
- Raw clip (absolute path), resolution, fps.
- What exactly: text/object, size (e.g. 1/3 of frame width), colour/material, entrance (e.g. "letters slam in one by one"), what to track.
- Style reference (optional) and output quality (4K / 1080p / 720p test).

## Workflow (gates - do not skip)
1. **Reference frame first (cheap):** screenshot of the footage + description → one reference image (e.g. `ai-broll`, image not video). Show it, get approval. Only then Blender.
2. **Analyse:** ffprobe (res, fps, duration), extract frames.
3. **Camera tracking** in Blender (headless, `blender -b --python script.py`): Movie Clip → detect features → track forward/back → solve camera (solve error < 0.5 px) → setup tracking scene. Type 3: object track or 2D track + plane instead.
4. **Per-frame mask** of the person/object: rembg `birefnet-portrait`/`birefnet-general` or SAM 2 → PNG sequence with alpha, used as holdout so the subject stays IN FRONT where needed.
5. **3D elements:** text (extrude, bevel, glossy material/HDRI), environment or ring/X; aligned to the solved camera; light matched to the footage (sun direction, colour temperature).
6. **Preview before render:** 3 stills (start, middle, end) + 1 composite → wait for "OK, render".
7. **Render:** EEVEE for speed (Cycles only if realism needs it) → PNG sequence or composite → ffmpeg H.264 (`-preset veryfast`, CRF 18), original audio back.
8. **QA:** 10 points frame by frame: no drift (< 2 px), clean mask (hair, edges), no flicker, nothing over the face unless intended (e.g. X on the chest).

## Rules
- No AI-generated frames in the final video: the AI image is ONLY a style reference.
- Simple and high quality beats complex: one strong element per shot.
- 3D text: max 3 words, readable on a phone; entrance ~0.5-0.8 s with overshoot; holds ≥ 1.5 s.
- This style is loud: use it for YouTube creators, ads, portfolio - not for formal/corporate brands unless asked.
- Weak machine: drop to 1080p/720p, EEVEE, fewer samples, and tell the user.

## Setup
- Blender (free, blender.org). Optional Blender MCP for interactive work - only `github.com/ahujasid/blender-mcp` (fake copies exist); headless scripts are enough for this skill.

Source: Zane Hoyer, "Claude Edits Like MrBeast with This Prompt (Real Footage)".
