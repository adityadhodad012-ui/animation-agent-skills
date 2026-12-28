---
name: blender-automation
description: Automate Blender with Python (bpy) — create objects, set keyframes, camera tracking, and render settings from scripts. Use for Blender scripting, batch rendering, or procedural scene tasks.
---

# Blender Automation (bpy)

## Rules (in order)

1. **Plan timing in frames first.** Decide fps and scene durations, run
   `python3 scripts/keyframe_plan.py --fps 24 --scenes "intro:3,walk:5"`
   and keyframe to that plan — never guess frame numbers mid-script.
2. **Clean the scene explicitly.** Delete default cube/camera/light or
   reuse them on purpose; never assume an empty file.
3. **Set the frame before keyframing.** `scene.frame_set(n)`, change the
   value, then `obj.keyframe_insert(data_path="location")`.
4. **Render settings in code.** Engine, resolution, fps, output path and
   format belong in the script so renders are reproducible.
5. **Run headless for batches:** `blender -b scene.blend -P script.py`.

## Scene setup pattern

```python
import bpy, math

# clean slate
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()

scene = bpy.context.scene
scene.render.engine = 'CYCLES'          # or 'BLENDER_EEVEE_NEXT' for speed
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.fps = 24
scene.frame_start, scene.frame_end = 1, 240
scene.render.filepath = '//renders/frame_'
scene.render.image_settings.file_format = 'PNG'
```

## Objects + keyframes

```python
bpy.ops.mesh.primitive_cube_add(size=2, location=(0, 0, 1))
hero = bpy.context.active_object
hero.name = 'Hero'

scene.frame_set(1)
hero.location = (-4, 0, 1)
hero.keyframe_insert(data_path='location')

scene.frame_set(72)                      # 3 seconds at 24 fps
hero.location = (4, 0, 1)
hero.keyframe_insert(data_path='location')

# ease the motion instead of linear robot movement
for fc in hero.animation_data.action.fcurves:
    for kp in fc.keyframe_points:
        kp.interpolation = 'BEZIER'
```

## Camera that tracks the subject

```python
bpy.ops.object.camera_add(location=(8, -10, 5))
cam = bpy.context.active_object
scene.camera = cam
track = cam.constraints.new(type='TRACK_TO')
track.target = hero
track.track_axis = 'TRACK_NEGATIVE_Z'
track.up_axis = 'UP_Y'
cam.data.lens = 50                        # mm; 35 wide, 85 portrait
```

## Lights

```python
bpy.ops.object.light_add(type='SUN', location=(6, -4, 10))
sun = bpy.context.active_object
sun.data.energy = 3
sun.rotation_euler = (math.radians(50), 0, math.radians(35))
# world fill so shadows are not pure black
scene.world.use_nodes = True
scene.world.node_tree.nodes['Background'].inputs[1].default_value = 0.4
```

## Rendering

```bash
blender -b scene.blend -P build_scene.py -a        # render animation
ffmpeg -framerate 24 -i renders/frame_%04d.png -c:v libx264 -pix_fmt yuv420p out.mp4
```

## Common mistakes

- **Keyframes all on frame 1** — changed values without `frame_set`
  between inserts; every key lands on the current frame.
- **Object moves but render does not** — keyframed `location` on the
  mesh data instead of the object, or animated a different object than
  the one in frame. Name objects and reference them by name.
- **Black/grey render** — no world background strength and no lights,
  or Cycles samples so low the image is noise. Start: world 0.4, sun 3.
- **Wrong scale** — Blender units are metres; a 2-unit cube is 2 m.
  Decide real-world scale before modelling anything.
- **Output overwritten / missing** — relative `//renders/` paths resolve
  from the .blend location; in headless runs save the file first.
- **EEVEE vs Cycles surprise** — glass, volumetrics and caustics need
  Cycles; EEVEE is for speed. Choose per shot, say which you chose.
