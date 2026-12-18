# Blocks for reference remakes (Remotion, pure CSS)

Shared helpers:
```tsx
const ease = Easing.bezier(0.16, 1, 0.3, 1);
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const p = (f: number, at: number, d: number, e = ease) => interpolate(f, [at, at + d], [0, 1], { ...clamp, easing: e });
const alpha = (hex: string, a: number) => hex + Math.round(a * 255).toString(16).padStart(2, "0"); // brand tints
```

**Extruded 3D text** — stacked text-shadows for depth, gradient-clipped front face:
```tsx
const Extrude = ({ text, size, color, dark, depth = 18 }) => {
  const sh = Array.from({ length: depth }, (_, i) => `${(i + 1) * 0.9}px ${(i + 1) * 1.1}px 0 ${dark}`).join(",");
  const c = { fontWeight: 900, fontSize: size, lineHeight: 0.9, letterSpacing: -size * 0.04, whiteSpace: "nowrap" };
  return <div style={{ position: "relative" }}>
    <div style={{ ...c, color: dark, textShadow: `${sh}, 0 ${size * .25}px ${size * .3}px rgba(0,0,0,.28)` }}>{text}</div>
    <div style={{ ...c, position: "absolute", inset: 0, color: "transparent", WebkitBackgroundClip: "text", backgroundClip: "text",
      backgroundImage: `linear-gradient(170deg,#fff 0%,${color} 38%,${color} 70%,${dark} 120%)` }}>{text}</div>
  </div>;
};
```

**Glossy orb with icon** — offset dark disc behind, radial highlight at 32 % / 26 %, inset shadow, small blurred spec
highlight top-left; rotate with `perspective(1200px) rotateY(..)` for a spinning coin.

**Floating shapes** — spheres (radial gradient white → colour → dark), rings (thick border), pills, cones (SVG path with a
3-stop gradient); each pops in with a spring staggered by 2 frames, then bobs `sin(frame/22 + phase)` and rotates slowly.

**Camera** — wrap a scene: `perspective: 1600` on the parent, child `scale(1 → 1.08) rotateX(tilt * (1 - t))`.
The camera never stops in a launch film.

**Whip transition** — last 6 frames: `translateX(±35 % width) scale(1.25) blur(28px)` with ease-in; first 7 frames the reverse.

**Zoom-through shot (dark)** — scene in: blur 22 → 0 and scale 0.92 → 1 over 9 frames; out: scale ×1.35, blur, `brightness(2.5)` over 6 frames.

**Word per beat** — mask (`overflow:hidden`), word slides up 110 % with a 4° rotation over 12 frames, each word on its 1/8 note.

**Sheen headline** — text clipped to `linear-gradient(100deg, c 0%, c x-12%, #fff x%, c x+12%, c 100%)` with x going −60 → 160 over 40 frames.

**Texture** — grain: SVG `feTurbulence` noise at 0.1–0.16 opacity, re-seeded every frame; halftone: `radial-gradient(color 22%, transparent 24%)`
at 18 px, masked to a corner with a radial mask.

**CSS phone** — width = 0.485 × height, radius 8.5 %, bezel 1.4 %, dark metal gradient, notch pill, diagonal glare overlay,
`rotateX/Y/Z` inside `perspective: 3h`. Glass card: `rgba(255,255,255,.14)` + `backdrop-filter: blur(18px)` + 1.5 px white 22 % border, springs down from above.

**Route on a map** — route as a list of points; for progress t find the segment, interpolate the arrow position and its angle
(`atan2`), draw the path up to t (`stroke-dasharray` on the full length), pan the map so the arrow stays in the upper third.
