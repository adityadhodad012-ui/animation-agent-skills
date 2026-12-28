#!/usr/bin/env python3
"""Turn scene durations into a frame-accurate keyframe plan (JSON).

Usage:
    python3 keyframe_plan.py --fps 24 --scenes "intro:3,walk:5,closeup:2"
"""
import argparse, json


def plan(fps, scenes):
    """scenes: list of (name, seconds). Frames are 1-based, Blender style."""
    out, frame = [], 1
    for name, seconds in scenes:
        frames = round(seconds * fps)
        out.append({"scene": name, "seconds": seconds, "frames": frames,
                    "start_frame": frame, "end_frame": frame + frames - 1})
        frame += frames
    return {"fps": fps, "total_frames": frame - 1,
            "total_seconds": round((frame - 1) / fps, 3), "scenes": out}


def parse_scenes(text):
    scenes = []
    for part in text.split(","):
        name, _, secs = part.partition(":")
        if not name.strip() or not secs:
            raise ValueError(f"bad scene '{part}', expected name:seconds")
        scenes.append((name.strip(), float(secs)))
    return scenes


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--fps", type=int, default=24)
    ap.add_argument("--scenes", required=True, help='e.g. "intro:3,walk:5"')
    a = ap.parse_args()
    print(json.dumps(plan(a.fps, parse_scenes(a.scenes)), indent=2))


if __name__ == "__main__":
    main()
