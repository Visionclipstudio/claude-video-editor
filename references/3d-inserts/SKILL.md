---
name: 3d-inserts
description: Use when a video needs a real 3D object as a graphic - a 3D logo, product turntable, device, 3D number or symbol - built in Blender (or imported as STL from Claude 3D Builds) and laid over footage or a motion scene with a transparent background. For 3D that must stick to a moving camera shot use tracked-3d-edits instead.
---

# 3D inserts (Blender)

A 3D insert is one strong object that shows what is being said. Captions, charts and normal graphics stay in HyperFrames.

## When
- Logo reveal, product or packaging, phone/laptop with the client's screen, one symbol or number for the key line.
- Not for: realistic people or animals, text the viewer must read, anything flat graphics show just as well.
- Max 1-2 per video, 3-5 s each. With a speaker: beside or below the face, never over it.

## Where the model comes from
1. **Built in Blender with Python** - default: logos (import the client's SVG, extrude, bevel), simple products, symbols.
2. **Claude 3D Builds** (claude.ai/new/3d-builds, beta on paid plans) - for shapes that are hard to script. The user makes it there
   and exports STL. STL carries shape only: no colour and no units, so materials and scale are set in Blender.
3. The client's own CAD/3D file. Never someone else's model or logo without rights.

## Workflow (gates - do not skip)
1. Beat map row: which word, which object, how it enters and leaves, seconds, layout.
2. Build the scene. Brand colours in the materials, soft key + fill + rim light, the whole object inside the frame.
3. **One still** in the final aspect ratio, laid over a real frame of the video → show it → wait for OK.
4. Animate: one move (turn, assemble or push-in), eased, with an entrance and an exit. No constant spinning.
5. Render frames with alpha and look at the first, middle and last one:
   `blender -b scene.blend --factory-startup -P scripts/render_alpha.py -- --out frames --size 1080x1920 --fps 30 --frames 1-150`
   Quick turntable of a bare STL: `blender -b --factory-startup -P scripts/render_alpha.py -- --stl part.stl --color 0.8,0.2,0.1 --out frames --frames 1-90`
   (`--color` is linear RGB, not hex; add `--still 20` for the approval still.)
6. Video with transparency for HyperFrames/ffmpeg:
   `ffmpeg -framerate 30 -i frames/f_%04d.png -c:v libvpx-vp9 -pix_fmt yuva420p -crf 20 -b:v 0 insert.webm`
   When ffmpeg reads it back, put `-c:v libvpx-vp9` before `-i insert.webm`, or the transparency is lost.
7. Composite, add a soft contact shadow if the object stands on something, SFX only when it lands. Then `quality-check`.

## Speed
Measured on an RTX 3070 Ti Laptop (8 GB), Blender 5.3, 1080x1920, one simple object:
| Engine | Per frame | 5 s at 30 fps | Use |
|---|---|---|---|
| EEVEE, 64 samples | ~0.6 s | ~1.5 min | default |
| Cycles, 64 samples + denoise | ~8 s (single frame, includes start-up) | up to ~20 min | glass, liquid, hero shot |

Heavier scenes take longer: time one frame before starting the full render.

## Checks
- Object fully in frame in every delivered format (9:16, 4:5, 16:9).
- No jagged edges on curves, no dark fringe on the transparent edge, no flicker between frames.
- Colours next to the brand hex still read as the brand colour after lighting.
- Keep the `.blend` and the script in the project so a colour or angle change is a re-render, not a rebuild.
