---
name: vox-explainer
description: Use when making a Vox-style explainer (16:9 or 9:16) that answers a question or explains how something works with collage, paper texture, highlighter, diagrams and narration.
---

# Vox-style explainer

Rendered with HyperFrames (GSAP); AI collage images through the `ai-broll` skill. Typical price: ~$1,000 for 30 s (script, visual design, animation, sound, one revision round).

## Visual language (default unless the client gives another)
- Paper/cardboard texture, slight grain; warm limited palette: paper cream, a dark, one strong accent (e.g. yellow #F5C518).
- Collage: cut-out photos with a 2-4 px white border and soft shadow, slightly rotated (±2-4°).
- Highlighter over key words, drawn left to right in ~0.4 s.
- Article/page screenshots with zoom and an underlined sentence.
- Diagrams, arrows and maps that draw themselves (stroke draw).
- Two type roles only: big text for the main idea, small labels for details - same roles in every scene.

## Workflow
1. A **question / mystery** at the core ("Why do traffic jams happen without an accident?"). No question, no Vox video.
2. Research (facts from sources, never invented numbers) → narration script → scene plan → style direction. SHOW all of it and wait for approval before production.
3. 30 s = three 10 s blocks: mystery/hook → mechanism → reveal/payoff.
4. Build the central scene (the mechanism) first, review, then opening and ending.
5. One shared style block (palette, textures, element shapes); each scene's action described separately. A style change = one place.
6. No text inside generated images; all text added at assembly.
7. Transitions by eye trace: the element we follow stays roughly in the same place in the next shot.
8. Assemble against the narration; labels only where they clarify, worded like the narration.
9. Sound: narration alone → music ducked -12 to -15 dB → SFX (one per key event) → master -14 LUFS.
10. Export and watch the whole video at normal speed.

## Rules (measurable)
- A label appears while the camera is still and stays ≥ 1.5 s.
- One idea per scene; show the mechanism close up on one element, then widen to the pattern.
- Timing budget: a revision that adds time to one part takes it from the SAME scene (shorten holds first, never speed up the key action); scene length and narration stay.
- Keep the previous version for comparison (v1, v2…).
- No recognisable real people in AI images without permission.

Source: Sanji Nai-Chien, "I Made a $1,000 Vox Explainer in 30 Seconds With AI".

## Variant: photoreal 3D "why X" explainer
Same question-and-answer structure without the paper collage: dark background, photoreal 3D macro shots, word-by-word captions at the top, camera always moving, one visual hit at the answer. Recipe: `reel-formats` (format 1).
