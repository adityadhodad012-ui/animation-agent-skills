---
name: 2d-animation-pipeline
description: Plan and produce 2D animation — frame-by-frame vs rigged/puppet, FPS timing and holds, squash and stretch, onion-skin workflow, and clean export. Use for 2D cartoon, explainer, or character animation tasks.
---

# 2D Animation Pipeline

## Rules (in order)

1. **Timing chart before drawing.** Decide fps, duration, and holds.
   Run `python3 scripts/frame_timing.py --seconds 2 --fps 24 --on twos`
   to see exactly how many drawings a shot needs.
2. **Choose the method per shot.** Frame-by-frame for organic action,
   rigged/puppet for dialogue and reusable characters, cut-out for speed.
3. **Key poses first, in-betweens after.** Story reads from keys; if the
   keys do not read in silhouette, in-betweens will not save the shot.
4. **Animate on twos by default** (12 drawings/sec at 24 fps). Ones for
   fast action and camera moves, threes/fours for slow holds.
5. **Export clean.** PNG sequence or ProRes with alpha if compositing;
   final H.264 only at delivery.

## Frame-by-frame vs rigged

| | Frame-by-frame | Rigged / puppet |
|---|---|---|
| Look | Organic, hand-drawn | Clean, consistent |
| Speed | Slow, every frame drawn | Fast once rig exists |
| Best for | Action, morphs, effects | Dialogue, series, explainers |
| Risk | Volume wobble, off-model | Stiff, floaty if over-eased |

Hybrid is normal: rigged body + frame-by-frame hands, hair, effects.

## Timing that feels alive

- **Anticipation:** small move opposite the action, 3–6 frames.
- **Ease in/out:** more drawings near poses, fewer mid-action.
- **Holds are acting:** a 12–24 frame hold on a reaction beats
  constant motion. Stillness makes movement read.
- **Squash & stretch:** preserve volume — squash wide = stretch tall.
  Fast objects stretch along motion; impacts squash on contact.
- **Arcs:** hands, heads and props travel in curves, not straight lines.
- **Follow-through:** hair, cloth, ears lag 2–4 frames behind the body.

## Production order

1. Storyboard / animatic with rough timing against audio
2. Layout: background + character placement per shot
3. Key poses -> breakdowns -> in-betweens -> clean-up
4. Colour, shading, effects (separate layers)
5. Composite: background, character, foreground, camera move
6. Export + check at full speed, then frame-step the problem areas

## Export recipes

```bash
# PNG sequence -> MP4 (24 fps)
ffmpeg -framerate 24 -i frame_%04d.png -c:v libx264 -pix_fmt yuv420p -crf 18 out.mp4
# with audio, exact sync
ffmpeg -framerate 24 -i frame_%04d.png -i voice.wav -c:v libx264 -pix_fmt yuv420p -c:a aac -shortest out.mp4
```

## Common mistakes

- **Everything on ones at 60 fps** — huge workload, motion looks like
  slow-motion soup. 24 fps timeline, twos for character, is the norm.
- **No holds** — constant movement reads as nervous; hold the beats.
- **Linear in-betweens** — evenly spaced drawings = robotic. Cluster
  drawings near key poses (ease), spread them mid-action.
- **Volume loss in squash** — character shrinks instead of deforming;
  widen when you squash, narrow when you stretch.
- **Drawing before timing** — beautiful frames, wrong duration, audio
  sync impossible. Animatic first, always.
- **Exporting delivery codec as master** — keep PNG/ProRes master;
  H.264 recompression destroys line art on re-upload.
