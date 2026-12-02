---
name: ai-broll
description: Use when a video needs AI-generated B-roll clips or images inserted into the edit, generated via fal.ai (Kling, Seedance, Nano Banana, GPT Image and others) from the transcript, with cost control.
---

# AI B-roll (fal.ai)

AI shots inserted into a video, generated through fal.ai (pay per use, no subscription, inputs not used for training).

## Setup (once)
- Key: `FAL_KEY=...` in `ai-broll/.env` (create it with fal's agent-connect flow, user-only file permissions, never committed). `scripts/fal_gen.py` loads it; `scripts/check_key.py` confirms it loads without printing it.
- `pip install fal-client`.
- Model ids change: check fal.ai/models before the first use in a session and write the chosen ids into the table.

| Purpose | Model id | Note |
|---|---|---|
| Text-to-video B-roll (5 s) | _fill on first use_ | Kling / Seedance |
| Image-to-video | _fill_ | |
| Image (background, start frame) | _fill_ | Nano Banana / GPT Image |

## Workflow
1. Read the transcript and the client's rules.
2. Propose 2-4 B-roll spots in a table and WAIT for approval:

| Time (s) | What is said | Shot | Length | Format |
|---|---|---|---|---|

3. Order of choice (AI is the last resort): client footage → screen recording / UI → AI video (concrete metaphor) → AI image + camera move (push-in / depth parallax).
4. Generate ONE test first; the rest only after OK:
   `python scripts/fal_gen.py --model <id> --prompt "<prompt>" --out <project>/broll/b01.mp4 --args "{\"duration\":\"5\",\"aspect_ratio\":\"9:16\"}"`
5. Insert as 1-2 s excerpts, never the full 5 s.
6. Check start/middle/end frames of each clip at full resolution.

## Prompt rules
- English, one clear scene: subject + action + setting + light + camera. Example: "Close-up of a child's hands stacking wooden blocks on a kitchen table, warm morning window light, slow push-in, shallow depth of field, realistic, 35mm film look."
- Always add `realistic, natural colors, no text, no logos, no watermark`.
- Formal brands: calm, realistic, premium - never cartoonish, neon or "AI fantasy".
- No recognisable real people, celebrities or brands. Format = the video's format.

## Edit rules (measurable)
- 1-2 s per B-roll; max 1 per ~8-10 s of speech; each scene used once.
- Always moving (add a slow push-in if the clip is static).
- Never over the first 2 s of a short (face + hook stay).
- Grade matched to the main footage. Speech continues; no audio from the AI clip.
- Never present an AI shot as real evidence (no fake proof, numbers or people).

## Saving credits
- Propose prompt + spot first; generate only after approval. One test first.
- Prefer image + camera move over AI video; AI video only where motion really matters.
- Nothing "just in case". Every generation is logged in `broll/broll-log.csv`; add the cost to client projects.
- 403 "Exhausted balance" = top up credits, do not retry.
