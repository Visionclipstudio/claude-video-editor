---
name: listing-reel
description: Use when turning one raw talking-head clip into a vertical reel with graphics BEHIND the person (cut-out, maps, charts, counters, measured lines, chips) - real estate listing reels, property/location tours, or "text behind person" style for any client.
---

# Listing reel / graphics behind the person

One raw clip of a property tour → a finished listing reel: the presenter is cut out, a map and a chart rise behind her, the bedroom count rolls up, the pool gets measured, listing chips pop in. Strong niche on Upwork (realtors, hotels, rentals, car dealers).

## Inputs (ask if missing)
- Raw clip with a person speaking.
- Facts: location, price, m², bedrooms, bathrooms, features (20 m pool, sea view…), contact/CTA.
- Brand: logo, colours, font. If none: propose an elegant style (dark + gold or white + black, serif titles) and wait for approval.

## Technique
1. Per-frame cut-out of the person: rembg `birefnet-portrait` (or SAM 2 for hard shots) → PNG sequence with alpha; feather 1-2 px; check hair, fingers, edges in motion (frames at 25/50/75 %).
2. Layers back to front: original clip → graphics (map, chart, big numbers, title) → cut-out person → captions/chips in front.
3. The graphic behind the person is big (title 15-25 % of frame height) so the person partly covers it → depth.
4. The person never hides key info (price, number) for more than 0.5 s.

## Building blocks (HyperFrames + GSAP)
- Hook (0-2 s): the cut-out "blinks" (short flash / scale 1 → 1.03) with a big title behind.
- Location map: stylised SVG map (or a text-free AI image), a pin drops, place name letter-spaced.
- Chart (e.g. price growth in the area): bars/line grow over ~1 s. Numbers ONLY from the client's data.
- Counter (bedrooms, m²): count-up ~1 s, then a small pop.
- Measurement (pool, terrace, plot): animated dimension line with arrows along the object + "20 m". Take the position from a frame where the object is visible; track it if the camera moves.
- Listing chips: small rounded labels (4 bed · 3 bath · 350 m²) in sequence, 3-4 frames apart (SVG icons).
- End CTA: agency logo + contact, 1.5-2 s.

## Rules (measurable)
- Captions 1-3 words, never over face/mouth, one caption style for the whole reel.
- Each graphic ≥ 1.5 s on screen; max one new graphic at a time (chips excepted).
- Enter ~0.5 s with slight overshoot, exit faster; nothing linear.
- Music elegant, -12 to -15 dB under speech; SFX only on visible events; master -14 LUFS.
- 1080×1920 (or source fps); keep ~250 px bottom and ~120 px right free for the app UI. Deliver a 4:5 version too.

## Before delivery
Edges clean, graphics really BEHIND the person, nothing key covered; every fact matches the client's data; -14 LUFS; watch it once at phone size.

## Portfolio
"Before → after" format: 2 s raw, then the finished reel. Use an invented property, clearly an example - never a real client's data without permission.
