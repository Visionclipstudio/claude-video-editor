---
name: reference-remakes
description: Rebuild the look and motion of a reference video (a launch film, a phone-UI reel, a podcast explainer) in the client's own brand, scene by scene, and check the result against the reference. Includes three worked recipes: pastel 3D launch film, dark premium film with a glass phone and a navigation map, and dark diagram cards over a talking-head podcast. Use when the user sends a video and says "make ours like this", "this style for the new video", "remake this for my brand".
---

# reference-remakes

A reference tells you *grammar* (pace, camera, how text and objects enter, transitions, texture), never content.
Keep the client's palette, fonts, logo and claims. Never copy logos, watermarks, names, copy or footage from the reference.

## 1. Read the reference before you build
1. Contact sheet, 2–4 frames per second: `ffmpeg -i ref.mp4 -vf "fps=2,scale=320:-1,tile=8x8" sheet_ref.jpg`.
   Look at it next to the music: list every scene with start time, length in bars, and its *one* hero move.
2. Write down per scene: background (flat, gradient, sky, room), depth cue (perspective tilt, floating objects, blur layers),
   how text arrives (word per beat, mask up, whip, zoom through), the transition out (whip blur, zoom through, circle wipe, hard cut on beat), texture (grain, halftone, bokeh).
3. Find the tempo (BPM) of your music and lay the scenes on a bar grid: `BAR = 60 / BPM * 4`. Scenes start on bars,
   words on 1/8 notes, the big drop on a downbeat. A remake on a different song keeps the *bar counts*, not the seconds.
4. Map the reference palette onto brand roles: background → brand light/dark, accents → brand colours, pastels →
   **tints of the brand colours** (the same hex with lower alpha / mixed with white). No new colours.

## 2. Build
- Write each scene as its own component with a `dur`; one timeline list `{start, end, Scene}`; one SFX list on the same grid.
- Reusable blocks (Remotion/React, all pure CSS — no 3D engine): [blocks.md](blocks.md).
- Build both formats from the start (16:9 and 9:16). Size everything from one unit `u = min(width, height) / 1080`.
- Same music and SFX across versions makes A/B with the user easy; only the picture changes.

## 3. Compare with the reference
- Render stills at the same moments as the reference sheet and put the two sheets side by side. Check: is the hero move the same
  size, is the density similar, does the camera ever stop (it should not in a launch film)?
- Then the normal checks: −14 LUFS, no black frames, accented letters render, safe zones in 9:16.

## Mistakes we already made (check these every time)
- Huge words that fit in 16:9 are **cut off at the sides in 9:16** — scale by width in portrait, or break the word.
- A moving ribbon/road/stripe **crossing the headline** — keep animated decoration behind or below the text block.
- Graphics popping in and out every few seconds in a talking video (**flicker**) — merge graphics closer than ~3 s into one panel that stays.
- A graphic still on screen when the next one starts — end each group ≥ 0.35 s before the next one.
- Remakes too literal: copying the reference's subject (its product, its 3D room) instead of finding the client's equivalent object.

## Recipes

### A. Pastel 3D launch film (bright, playful, 30 s)
Reference grammar: tilted 3D room, glossy plastic objects floating, kinetic words one per beat, a giant 3D word at the drop,
sky with clouds, circle wipe to a clean end card. Our build:
| scene | bars | what happens |
|---|---|---|
| intro | 4 | pastel room of floating spheres/cones/rings, logo spins in like a coin, name below |
| slogan | 4 | 4 words, one per beat, each on its own brand-colour plate; last word zooms into camera |
| drop | 2 | giant extruded letters fly at camera, scene in perspective slowly tilting |
| offers ×N | 1 each | per offer: own gradient, glossy orb with an icon, huge outline number 01–0N behind |
| proof | 2 | one big 3D number + a ring that fills |
| world | 2 | moving clouds, floating globe, small floating chips |
| outro | 2 | colour circle covers the frame, ribbon, tagline, URL |
Texture over everything: grain 0.12–0.16, halftone dots in two corners, whip-blur transitions.

### B. Dark premium film with a glass phone (night, cinematic)
Reference grammar: a phone flies in at an angle, lock screen, notification drops in, camera dives *into* the screen;
a map with a route drawn by a travelling arrow; phone ends on a black screen with the logo.
Our build: night background with one soft brand glow, vignette and dust bokeh; neon perspective road and light trails
for speed; white headline with a moving sheen; scenes enter and leave by zooming through with blur;
phone in CSS (rotateX/Y/Z, inner glare), glass notification card (`backdrop-filter: blur`), route = polyline points with
the arrow interpolated along it and the line drawn behind it, map pans to keep the arrow in the upper third.

### C. Dark diagram cards over a talking-head podcast
Reference grammar: dark teal cards, hexagon tiles with icons, numbered steps, the current one glowing, the rest dim;
a triangle of three linked concepts; small chips with icons next to the speaker; key-line captions with one accent phrase.
Rules that came out of feedback:
- Steps stay in a **side panel next to the speaker** for the whole section; light the step that is being said, future ones blurred/dim.
- Linked concepts light up in the order the speaker explains them — never all at once.
- Captions: only the key line of a passage, accent colour on 1–3 words — not every word.
- Hide cuts with a change of framing (wide ↔ close); zoom smoothly inside a shot, jump only on a cut.
- Fill long passages without graphics with a quiet element (numbered lower band, bracket strip, centre card) instead of leaving them empty.
