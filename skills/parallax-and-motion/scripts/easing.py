#!/usr/bin/env python3
"""Generate eased keyframe values for camera moves and motion graphics.

Usage:
    python3 easing.py --curve ease-in-out --frames 24 --from 1.0 --to 1.12
"""
import argparse, math

CURVES = {
    "linear": lambda t: t,
    "ease-in": lambda t: t * t,
    "ease-out": lambda t: 1 - (1 - t) ** 2,
    "ease-in-out": lambda t: 2 * t * t if t < 0.5 else 1 - (-2 * t + 2) ** 2 / 2,
    "ease-out-cubic": lambda t: 1 - (1 - t) ** 3,
    "ease-out-back": lambda t: 1 + 2.70158 * (t - 1) ** 3 + 1.70158 * (t - 1) ** 2,
}


def values(curve, frames, start, end):
    fn = CURVES[curve]
    if frames < 2:
        return [start]
    return [start + (end - start) * fn(i / (frames - 1)) for i in range(frames)]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--curve", choices=list(CURVES), default="ease-in-out")
    ap.add_argument("--frames", type=int, default=24)
    ap.add_argument("--from", dest="start", type=float, default=0.0)
    ap.add_argument("--to", dest="end", type=float, default=1.0)
    a = ap.parse_args()
    for i, v in enumerate(values(a.curve, a.frames, a.start, a.end), 1):
        print(f"frame {i:>3}: {v:.4f}")


if __name__ == "__main__":
    main()
