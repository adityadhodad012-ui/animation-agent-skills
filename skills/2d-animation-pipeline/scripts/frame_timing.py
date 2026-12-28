#!/usr/bin/env python3
"""Frame chart for a 2D shot: drawings needed at a given fps and hold.

Usage:
    python3 frame_timing.py --seconds 2 --fps 24 --on twos
"""
import argparse

HOLDS = {"ones": 1, "twos": 2, "threes": 3, "fours": 4}


def chart(seconds, fps, hold):
    frames = round(seconds * fps)
    drawings = -(-frames // hold)  # ceil
    return {"seconds": seconds, "fps": fps, "hold_frames": hold,
            "total_frames": frames, "drawings_needed": drawings,
            "drawings_per_second": round(drawings / seconds, 2) if seconds else 0}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--seconds", type=float, required=True)
    ap.add_argument("--fps", type=int, default=24)
    ap.add_argument("--on", choices=list(HOLDS), default="twos")
    a = ap.parse_args()
    c = chart(a.seconds, a.fps, HOLDS[a.on])
    print(f"{c['seconds']}s at {c['fps']} fps on {a.on}: "
          f"{c['total_frames']} frames, {c['drawings_needed']} drawings "
          f"({c['drawings_per_second']}/sec)")
    for i in range(c["drawings_needed"]):
        start = i * c["hold_frames"] + 1
        end = min(start + c["hold_frames"] - 1, c["total_frames"])
        print(f"  drawing {i+1:>3}: frames {start}-{end}")


if __name__ == "__main__":
    main()
