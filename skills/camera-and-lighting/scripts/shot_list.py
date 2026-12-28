#!/usr/bin/env python3
"""Build a timed shot list from a total duration and shot names.

Usage:
    python3 shot_list.py --duration 30 --shots "wide,medium,closeup,orbit"
    python3 shot_list.py --duration 60 --shots "wide:10,closeup:20,orbit:30"
"""
import argparse

MOVES = {"wide": "static / slow dolly out", "medium": "slow dolly in",
         "closeup": "static, slight push", "orbit": "arc 90-180 deg, ease-in-out",
         "pan": "pan following action", "crane": "crane up reveal",
         "tracking": "track alongside subject", "aerial": "slow aerial drift"}


def shot_list(duration, shots):
    """shots: list of (name, weight). Returns timed rows summing to duration."""
    total_w = sum(w for _, w in shots)
    rows, t = [], 0.0
    for i, (name, w) in enumerate(shots):
        dur = duration * w / total_w
        if i == len(shots) - 1:
            dur = duration - t
        rows.append({"shot": i + 1, "type": name, "start": round(t, 2),
                     "end": round(t + dur, 2), "seconds": round(dur, 2),
                     "move": MOVES.get(name.lower(), "static, eased")})
        t += dur
    return rows


def parse_shots(text):
    shots = []
    for part in text.split(","):
        name, _, w = part.partition(":")
        shots.append((name.strip(), float(w) if w else 1.0))
    return shots


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--duration", type=float, required=True, help="total seconds")
    ap.add_argument("--shots", required=True, help='e.g. "wide,closeup,orbit" or weighted "wide:1,closeup:2"')
    a = ap.parse_args()
    for r in shot_list(a.duration, parse_shots(a.shots)):
        print(f"Shot {r['shot']:>2}  {r['start']:6.2f}-{r['end']:6.2f}s  "
              f"{r['type']:<10} {r['move']}")


if __name__ == "__main__":
    main()
