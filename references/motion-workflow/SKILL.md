---
name: motion-workflow
description: Stylised motion video in 6 steps with checkpoints — style training from reference images, style test (3 stills), animation test, storyboard, final edit, iteration. Use when the user says "make a video in this style", "learn this style", "motion graphics in the style of …", "storyboard", or gives reference images / Pinterest captures for a style.
---

# motion-workflow

Source: 100x Engineers, "Claude Edited This Video (And I'll Teach You How)".
The point: **don't jump straight into the edit.** Every step is a checkpoint; the user approves, only then comes the next one. It saves tokens and gives a better result.

## Always read first
- the project's `EDITING-RULES.md` (rules from feedback take priority)
- the client's `BRAND.md`, if there is a client; [styles/](../../styles/) (styles that already exist)
- the music log, if there is one (always new music)

## 1. Sources
Everything in one folder: script (text), talking head, voiceover, logo, photos. If the footage is longer than 1–2 min, split it into pieces (scenes or In–Out) and work piece by piece.

## 2. Style training (no editing!)
- 15–20 reference images of the **same** style (Pinterest, Cosmos, or your own style library). What they show doesn't matter, the style does.
- Prompt: "First learn the style. Don't edit yet. Describe what you understand: palette (hex), shapes and elements, textures, typography, motion."
- Write the result down as a style: name, description, palette, fonts, elements, textures, motion, forbidden. Save it in the project (`style.md`).
- Wait for "approved".

## 3. Style test
3 stills in this style from 3 different lines of the script. Show them (frames). If they are inconsistent, the references are to blame: replace them, don't fix it with words.

## 4. Animation test
Animate the first still from step 3 exactly to its script line (3–5 s). Get motion, curves and tempo approved before building the whole.

## 5. Storyboard
Two ways:
- Claude proposes a storyboard from the script (line → what is on screen → motion → sound), the user cuts and adds; or
- the user writes their own storyboard (e.g. "text comes in front of me", "text goes behind me"), Claude critiques it and suggests improvements.
A few rounds, until it is approved. Rules: every scene has its own kind of motion, text readable (~1 s per word + 1 s), hook within 2–3 s, cuts on the music.

## 6. Edit
"Use the approved storyboard, script and style and make the final video." Medium effort, high for demanding animations.
After building: render key frames and look at them (overlaps, cut-off letters, readability, safe area), sound −14 LUFS, speech above music.

## 7. Iteration
The first draft is only a draft. Fix every note and write it as a measurable rule in the project's or client's `EDITING-RULES.md`.

## Extra
- Text **behind the speaker** needs a mask of the person (segmentation): see `text_behind.py` in [motion-inserts](../motion-inserts/SKILL.md), or Roto Brush in After Effects.
- Editing in Premiere: [premiere-bridge](../premiere-bridge/SKILL.md).
