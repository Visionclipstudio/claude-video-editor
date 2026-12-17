# Photo layers → 2.5D parallax (Nano Banana 3 + HyperFrames)

When: a photo (person, product, room, client) has to COME ALIVE in the video instead of a static Ken Burns move;
a title should go BEHIND a person or a hill; a thumbnail with text behind the head; a hero on a scroll page.
For VIDEO footage of a speaker keep using `text_behind.py` (frame-by-frame segmentation) — this is for photos.

## 1. Layers
`python scripts/nb_layers.py photo.jpg --layers 4 --describe "sky; hills; person; grass in front" --size 2K`
- Run `--estimate` first and tell the user the price (rule: AI generation = price + a "yes"). ~$0.05 per layer at 2K, ~$0.11 at 4K.
- 3–4 layers are enough. More layers = more mistakes on the edges.
- Check `preview.html` and compare the face/product with the original 1:1. A changed face, logo or text = throw it away.
- You can change a single layer (another background colour, a gold watch) — always one layer at a time, the others stay.

## 2. HyperFrames
All layers share one canvas → each is an `<img>` over the whole frame, `object-fit:cover`, same size.
Motion = each layer moves by its depth factor (`depth` from `layers.json`, 0 = back, 1 = front):
```js
// camera "push" over 4 s: back layers barely move, front layers move the most
layers.forEach((el, i) => {
  const d = depth[i];
  tl.fromTo(el, {scale: 1.04 + d*0.02, x: 0}, {scale: 1.04 + d*0.10, x: -30*d, duration: 4, ease: "power1.inOut"}, 0);
});
```
- Text BEHIND the person: `<div class="title">` in the DOM between the background layer and the person layer (z-index), entrance with a mask/blur.
- Back/front difference max ~8 % scale in 4 s — more looks like an edge mistake (it uncovers the hole in the background).
- Check the layer edges on a still at the largest offset (`hyperframes snapshot --at`); holes = smaller move.
- The motion rules still apply: every text has an entrance and an exit, nothing grows from 0, one hero move per scene.

## 3. Thumbnail
Background layer + 2–4 words BEHIND the person's head + person layer in front. The person = a real frame, never a generated one.
