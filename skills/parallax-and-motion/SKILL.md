---
name: parallax-and-motion
description: Add life to still images and 2D scenes — layered parallax, pan/zoom (Ken Burns), easing curves, and depth separation. Use for image-based video, explainer scenes, and motion graphics from stills.
---

# Parallax and Motion

## Rules (in order)

1. **Separate layers before moving anything.** Background, midground,
   subject, foreground. Parallax is just layers moving at different
   speeds — no layers, no parallax.
2. **Never move linearly.** Ease in and out. Generate values with
   `python3 scripts/easing.py --curve ease-in-out --frames 72`.
3. **Slow is premium.** A 5–10% zoom over 5–8 seconds reads cinematic;
   30% zoom in 2 seconds reads like a slideshow accident.
4. **Overscan every layer.** Scale layers 105–115% so edges never show
   during pan/zoom.
5. **One hero move per shot.** Zoom *or* pan *or* parallax drift.

## Layer speeds (relative to camera move)

| Layer | Speed factor | Notes |
|---|---|---|
| Sky / far background | 0.1–0.2 | barely moves |
| Far buildings / hills | 0.3–0.4 | |
| Midground | 0.5–0.7 | |
| Subject | 1.0 | reference |
| Foreground (leaves, frame) | 1.3–1.8 | moves most, adds depth |

Foreground slightly blurred (2–6 px) sells depth more than any speed.

## Ken Burns recipe (ffmpeg)

```bash
# slow zoom-in on a still, 6 seconds at 30 fps, 1920x1080 out
ffmpeg -loop 1 -i still.jpg -vf \
 "scale=3840:2160,zoompan=z='min(zoom+0.0008,1.12)':d=180:s=1920x1080:fps=30" \
 -t 6 -c:v libx264 -pix_fmt yuv420p out.mp4
```

Upscale first (2x) or zoompan jitters. For pan, animate `x`/`y` in
zoompan with an eased expression, or render frames from a script.

## Easing curves

| Curve | Feel | Use |
|---|---|---|
| linear | mechanical | almost never |
| ease-out | snappy arrival | UI, entrances, camera stops |
| ease-in | accelerating exit | exits, falls |
| ease-in-out | smooth, cinematic | camera moves, zooms |
| ease-out-back | playful overshoot | titles, stickers, pop-ins |

## Depth tricks without 3D

- **Atmospheric perspective:** far layers lighter, bluer, lower contrast.
- **Scale + blur:** foreground big and blurred, background small/sharp.
- **Light direction consistency** across layers or the composite
  looks pasted.
- **Contact shadow** under the subject anchors it to the ground plane.

## Common mistakes

- **Edge reveal** — layer scaled exactly to frame, pan shows black
  borders. Overscan 10% minimum.
- **Jittery zoompan** — source image same size as output. Upscale 2x
  before zoompan, or render frames externally.
- **All layers same speed** — that is a pan, not parallax. Spread the
  speed factors.
- **Linear everything** — constant speed starts/stops feel robotic.
  Ease the first and last 20% of every move.
- **Zooming into a low-res area** — check effective resolution at max
  zoom; if it drops below output size, shorten the zoom.
- **Parallax on faces** — warping a face across layers looks wrong;
  keep people on one layer, move the world around them.
