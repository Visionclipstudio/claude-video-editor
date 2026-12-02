---
name: saas-launch-motion
description: Use when making a SaaS/tech/product launch motion video, UI animation or app promo for a client (e.g. Upwork), or when finding and pitching such jobs.
---

# SaaS launch motion video

Rendered as code (HyperFrames + GSAP), never hand keyframes. Market: a 30 s SaaS/tech launch video sells for roughly $1,500-10,000; a solo editor can start around $1,000, deliver in 1-2 days and turn revisions in an hour.

## Part A - finding clients (Upwork)
Searches: `SaaS launch video`, `product launch video`, `UI animation`, `app promo video`, `SaaS explainer`, `motion graphics product video`.

Four checks before spending Connects (all four = apply):
1. **Client pays:** payment verified, $10K+ spent, hire rate > 50 %.
2. **Fresh:** sort by Newest; posted < 30 min ago.
3. **Competition:** < 15 proposals, 0 interviewing.
4. **Money:** open their website - recent funding or an upcoming launch = budget and deadline.
Exception: a brand-new client (0 hires, low budget) that is a real company → apply at your real price (little competition).

Proposal structure:
- The first two lines (visible in the preview) are about THEM, in their words from the post. Never "Hi, I'm a motion designer with X years…".
- Order: their task → your solution (a short concept of the video) → a clear deadline.
- The concept replaces a portfolio: hook, problem, fix, payoff with their product.
- A small first milestone (storyboard + one style frame) removes their risk.

```
Your [product] launch needs a [length] [keyword from post] that shows [core benefit] in the first seconds.

Here's how I'd build it:
1. Hook – [specific opening with their UI]
2. Problem – [the pain their users feel]
3. Fix – [their product solving it, real UI from Figma]
4. Payoff – [result + logo + CTA]

First milestone: storyboard + one style frame in 24 h, so you see the direction before committing.
Full video: [X] days, 1920×1080 @ 60 fps + vertical cut.

Can you share your Figma file and brand fonts?
```
Only DRAFT proposals; the user sends them.

## Part B - making the video
**Storyboard first, then animation.** Without it scenes come in random order and everything moves at once. Table approved before code:

| # | Time (s) | On screen | Motion / camera | Text |
|---|---|---|---|---|

Story is always: **hook → problem → fix with the product → payoff (result + logo + CTA).** A scene that serves none of these goes.

**Inputs (do not start without them):** brief, approved storyboard, brand colours (hex) and font files, backgrounds, UI from Figma **as SVG, never screenshots** (SVG stays sharp when zooming on a button).

Motion rules (measurable):
- An important element stays ~1.5 s on screen.
- Enter ~0.5 s with slight overshoot (`back.out(1.4)`); exit faster (~0.3 s). Nothing linear. Camera: ease in and out.
- Click = short press (scale 0.96 → 1, ~0.12 s). Cursor moves along an arc.
- **Nothing ever fully stops.** Group related elements and move the group; stagger 2-4 frames; the next move starts before the previous settles.
- Cards enter one by one; the check mark appears only after the card lands. Count-ups last ~1 s.

Specs: 1920×1080 @ 60 fps; canvas locked, everything positioned from the CENTRE (Figma is often 1440 wide); fonts loaded before the first frame; safe zones for a vertical 1080×1920 cut, always delivered too; one code block per scene.

First-render fixes in one sentence each:
- Layout escapes the canvas → "Lock canvas to 1920×1080, position everything relative to center."
- Wrong font → "Load the font before rendering anything."
- Counter jumps in one frame → "Count-up lasts ~1 s."
- Cards arrive together → "Bring them in one by one, a few frames apart; check mark after each card lands."
- Camera too fast → "Slow the pan, ease in and out."

Before delivery: full-res frames at every scene change and click; right font everywhere; nothing off canvas; vertical cut not clipped; smooth 60 fps; licensed music/SFX; -14 LUFS. Client revision = one line of code + re-render.

Source: Sanji Nai-Chien, "How I Make $880/Day with AI Motion Design".
