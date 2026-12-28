---
name: camera-and-lighting
description: Plan cinematic camera moves and lighting for 3D/2D animation — shot lists, dolly/pan/orbit moves, three-point lighting, focal length, depth of field. Use before animating any scene or shot.
---

# Camera and Lighting

## Rules (in order)

1. **Shot list before animation.** Break the duration into shots with a
   purpose each. Run `python3 scripts/shot_list.py --duration 30
   --shots "wide,medium,closeup,orbit"` for a timed plan.
2. **One move per shot.** Dolly *or* pan *or* orbit. Combined moves read
   as accidents unless choreographed.
3. **Ease every move.** Camera starts and ends slow (ease-in-out);
   constant-speed camera looks like a security camera.
4. **Light in three points.** Key (main), fill (soft, opposite, weaker),
   rim/back (separates subject from background).
5. **Focal length is a mood choice.** 24–35 mm wide/energetic, 50 mm
   natural, 85 mm compressed/portrait. Say which and why.

## Camera moves cheat sheet

| Move | Effect | Typical use |
|---|---|---|
| Static | Calm, lets action speak | Dialogue, product hero |
| Dolly in | Growing intensity | Reveal, emotional beat |
| Dolly out | Context, loneliness | Endings, establishing |
| Pan | Follow / survey | Action follow, landscape |
| Orbit (arc) | Dimensionality, hero moment | Product, character intro |
| Crane up/down | Scale, power shift | Openings, transitions |
| Handheld shake | Energy, realism (use tiny amounts) | Action, documentary |

Move speed guide: a full orbit in 6–10 s feels premium; under 3 s feels
like a turntable ad. Dolly covering half the distance to subject over
the shot duration is a safe default.

## Three-point lighting recipe

- **Key:** directional/sun or area light, 45° to the side, 45° up,
  intensity 1.0 (reference), casts the shadow.
- **Fill:** hemisphere/ambient or soft area from camera side,
  intensity 0.25–0.4 of key, no shadow.
- **Rim:** spot/point behind subject aimed at camera side edges,
  intensity 0.6–1.0, creates the outline that separates subject from bg.
- **Background** slightly darker or a different hue than the subject;
  if subject and background match in brightness, the shot looks flat
  no matter how good the model is.

## Depth of field

- three.js: post-processing BokehPass, or fake it with fog + vignette.
- Blender: camera `depth_of_field.use_dof = True`, focus object set,
  `aperture_fstop` 1.4–2.8 for strong blur, 5.6+ for mostly sharp.
- DOF is expensive and can hide story detail; use it for closeups.

## Composition quick rules

- Subject on a rule-of-thirds intersection, looking room in front of
  the face/action direction.
- Headroom small in closeups; horizon on a third, never dead centre
  unless the symmetry is the point.
- Foreground element (branch, doorway, particles) adds depth cheaply.

## Common mistakes

- **Flat, washed-out shot** — only ambient/hemisphere light. Add a
  directional key with shadows and a rim light.
- **Camera clipping through walls/objects** — path not checked against
  scene bounds; keep the camera inside the set or raise near plane.
- **Motion sickness** — fast orbit + wide lens + no easing. Slow down,
  ease, narrow the lens.
- **Subject lost in background** — same brightness/hue behind subject.
  Darken or recolour the background, add rim light.
- **Every shot the same size** — wide/medium/closeup variety is what
  makes a sequence feel edited instead of recorded.
- **Lighting changes between shots** — keep one rig per scene; move the
  camera, not the sun, unless time-of-day is the story.
