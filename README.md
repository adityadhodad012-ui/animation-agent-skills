# Animation Agent Skills

**Agent Skills that teach coding agents to do 3D and 2D animation correctly.**

## The problem

Ask a coding agent for a three.js scene, a Blender script, or a 2D
animation and you usually get code that *looks* right but breaks in
practice: black renders (no lights), cameras inside objects, animation
loops tied to frame rate, keyframes at wrong frames, janky linear motion,
mouth shapes that never match the dialogue. The agent knows syntax; it
does not know the workflow.

## Who this is for

- Creators making animated videos with AI coding assistants
- Developers adding 3D scenes, product shots, or explainer animation
- Anyone using Claude Code, Codex, or Cursor for motion work

## The gap

Agent Skills are trending, but almost all public packs cover web dev,
testing, or docs. Animation-specific skills — camera, lighting, timing,
lip-sync, easing — barely exist, even though that is exactly where agents
make the most visible mistakes.

## The solution

Six focused `SKILL.md` skills, each with concrete rules, code patterns,
a **Common mistakes** section, and a small tested helper script.

| Skill | Type | What it fixes |
|---|---|---|
| [threejs-3d-scene](skills/threejs-3d-scene/SKILL.md) | 3D | Black scenes, broken cameras, frame-rate-dependent motion |
| [blender-automation](skills/blender-automation/SKILL.md) | 3D | bpy scripting, keyframes, render settings |
| [camera-and-lighting](skills/camera-and-lighting/SKILL.md) | 3D/2D | Flat shots, bad lighting, no shot planning |
| [2d-animation-pipeline](skills/2d-animation-pipeline/SKILL.md) | 2D | FPS timing, holds, squash & stretch, export |
| [lip-sync-2d](skills/lip-sync-2d/SKILL.md) | 2D | Mouth shapes (visemes) that match dialogue |
| [parallax-and-motion](skills/parallax-and-motion/SKILL.md) | 2D | Parallax layers, Ken Burns, easing instead of linear drift |

## Install

Copy the skill folders you want into your agent's skills directory:

```bash
# Claude Code
cp -r skills/threejs-3d-scene ~/.claude/skills/

# Codex
cp -r skills/threejs-3d-scene ~/.codex/skills/

# Cursor: copy into .cursor/skills/ in your project
cp -r skills/threejs-3d-scene .cursor/skills/
```

Then just ask, for example: *"Make a three.js scene of a rotating product
on a table, soft studio lighting, export a 5-second video."* The skill
loads automatically when the task matches its description.

## Helper scripts

Every skill ships a dependency-free Python helper (timing plans, shot
lists, viseme maps, easing values, a three.js starter scene). Run any of
them with `--help`.

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## License

MIT — free to use, copy, and adapt.
