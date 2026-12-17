#!/usr/bin/env python3
"""Split a photo into layers with Nano Banana 3 (gemini-nano-banana-3) for 2.5D parallax in HyperFrames,
"text behind the person" on photos, thumbnails and scroll pages.

  python nb_layers.py photo.jpg --out layers/                     # 4 layers, 2K
  python nb_layers.py photo.jpg --layers 3 --describe "sky; hills; person"  # name the layers yourself, back to front
  python nb_layers.py photo.jpg --estimate                        # price only

Output: layers/layer_0.png (opaque background, person removed, gap filled in) ... layer_N.png (transparent PNGs,
all on the same canvas, pixel-aligned) + layers.json + preview.html (move the mouse = parallax).
Needs: pip install google-genai + env GEMINI_API_KEY (paid account). The photo is sent to Google. ~$0.05 per layer at 2K.
RULE: faces and products must stay REAL (nothing invented); compare with the original after generating.
"""
import argparse, base64, json, os, sys
from pathlib import Path

USD = {"1K": 0.034, "2K": 0.050, "4K": 0.113}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("image")
    ap.add_argument("--out", default=None, help="output folder (default <name>_layers)")
    ap.add_argument("--layers", type=int, default=4)
    ap.add_argument("--describe", default="", help="layers from back to front, separated by ;")
    ap.add_argument("--size", choices=list(USD), default="2K")
    ap.add_argument("--model", default="gemini-nano-banana-3")
    ap.add_argument("--estimate", action="store_true")
    a = ap.parse_args()

    img = Path(a.image)
    if not img.exists():
        sys.exit(f"File not found: {img}")
    usd = USD[a.size] * a.layers + 0.01
    print(f"Estimate: {a.layers} layers @ {a.size} ~ ${usd:.2f} ({a.model})")
    if a.estimate:
        return
    if not os.environ.get("GEMINI_API_KEY"):
        sys.exit("GEMINI_API_KEY is missing (Google AI Studio, paid account).")
    try:
        from google import genai
    except ImportError:
        sys.exit("Missing package: pip install google-genai")

    mime = "image/png" if img.suffix.lower() == ".png" else "image/jpeg"
    order = f" Layers from back to front: {a.describe}." if a.describe else \
        " Choose the layers by depth (background, middle ground, main subject, foreground objects)."
    prompt = (f"Decompose this image into {a.layers} separate full-canvas registered PNG layers, keeping every element "
              f"at its EXACT canvas coordinates and scale. Layer 0 is the opaque backdrop with the subjects removed and "
              f"the hidden area filled in naturally. Layers 1-{a.layers-1} are transparent PNGs with one depth plane each."
              f"{order} Do not change faces, logos, text or product details. Return one image per layer, back to front, "
              f"and before each image one text line 'LAYER n: <short name>'.")
    client = genai.Client()
    it = client.interactions.create(
        model=a.model,
        input=[{"type": "image", "mime_type": mime, "data": base64.b64encode(img.read_bytes()).decode()},
               {"type": "text", "text": prompt}],
        response_format={"type": "image", "mime_type": "image/png", "image_size": a.size},
        generation_config={"thinking_level": "high"},
    )
    out = Path(a.out or f"{img.stem}_layers"); out.mkdir(parents=True, exist_ok=True)
    names, files, pending = [], [], None
    for step in it.steps:
        if step.type != "model_output":
            continue
        for block in step.content:
            if getattr(block, "type", "") == "text" and block.text:
                for line in block.text.splitlines():
                    if line.strip().upper().startswith("LAYER"):
                        pending = line.split(":", 1)[-1].strip()
            elif getattr(block, "data", None):
                f = out / f"layer_{len(files)}.png"
                f.write_bytes(base64.b64decode(block.data))
                files.append(f.name); names.append(pending or f"layer {len(files)-1}"); pending = None
    if not files:
        sys.exit("The model returned no images. Reply: " + (it.output_text or "")[:500])
    meta = {"source": img.name, "model": a.model, "size": a.size,
            "layers": [{"file": f, "name": n, "depth": round(i / max(1, len(files) - 1), 2)}
                       for i, (f, n) in enumerate(zip(files, names))]}
    (out / "layers.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    imgs = "\n".join(f'<img src="{l["file"]}" data-d="{l["depth"]}">' for l in meta["layers"])
    (out / "preview.html").write_text(f"""<!doctype html><meta charset=utf-8><title>layers</title>
<style>body{{margin:0;background:#111;display:grid;place-items:center;height:100vh}}
#s{{position:relative;width:min(90vw,90vh*.66);aspect-ratio:auto;overflow:hidden}}
#s img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform .1s}}
#s img:first-child{{position:relative}}</style><div id=s>{imgs}</div>
<script>addEventListener('mousemove',e=>{{const x=e.clientX/innerWidth-.5,y=e.clientY/innerHeight-.5;
document.querySelectorAll('#s img').forEach(i=>{{const d=+i.dataset.d;
i.style.transform=`translate(${{-x*40*d}}px,${{-y*24*d}}px) scale(${{1.06+d*.04}})`}})}})</script>""", encoding="utf-8")
    print(f"{len(files)} layers -> {out}  (open preview.html; check the face/product against the original)")


if __name__ == "__main__":
    main()
