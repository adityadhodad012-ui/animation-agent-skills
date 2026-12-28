#!/usr/bin/env python3
"""Rough text -> viseme (mouth shape) sequence for 2D lip-sync first pass.

Usage:
    python3 viseme_map.py "Namaste doston, kaise ho"
    python3 viseme_map.py "Hello everyone" --fps 24
"""
import argparse

# digraphs first, then single letters (Latin) and Devanagari basics
DIGRAPHS = {"th": "L", "sh": "E", "ch": "E", "ph": "FV", "oo": "O",
            "ee": "E", "aa": "OPEN", "ai": "OPEN", "au": "O", "ou": "O"}
LETTERS = {
    "m": "MBP", "b": "MBP", "p": "MBP", "f": "FV", "v": "FV",
    "a": "OPEN", "e": "E", "i": "E", "o": "O", "u": "U", "w": "U",
    "l": "L", "n": "L", "t": "L", "d": "L", "s": "E", "z": "E",
    "k": "E", "g": "E", "h": "OPEN", "r": "E", "y": "E", "j": "E",
    "c": "E", "q": "U", "x": "E",
    "अ": "OPEN", "आ": "OPEN", "इ": "E", "ई": "E", "उ": "U", "ऊ": "O",
    "ए": "E", "ऐ": "OPEN", "ओ": "O", "औ": "O",
    "क": "E", "ख": "E", "ग": "E", "घ": "E", "च": "E", "छ": "E",
    "ज": "E", "झ": "E", "ट": "L", "ठ": "L", "ड": "L", "ढ": "L",
    "त": "L", "थ": "L", "द": "L", "ध": "L", "न": "L", "प": "MBP",
    "फ": "FV", "ब": "MBP", "भ": "MBP", "म": "MBP", "य": "E",
    "र": "E", "ल": "L", "व": "FV", "श": "E", "स": "E", "ह": "OPEN",
    "ा": "OPEN", "ि": "E", "ी": "E", "ु": "U", "ू": "O",
    "े": "E", "ै": "OPEN", "ो": "O", "ौ": "O", "ं": "E",
}


def visemes(text):
    """Return list of (chunk, viseme); spaces become REST, repeats merged."""
    out, i, s = [], 0, text.lower()
    while i < len(s):
        if s[i].isspace():
            if out and out[-1][1] != "REST":
                out.append((" ", "REST"))
            i += 1
            continue
        two = s[i:i + 2]
        if two in DIGRAPHS:
            chunk, v, i = two, DIGRAPHS[two], i + 2
        elif s[i] in LETTERS:
            chunk, v, i = s[i], LETTERS[s[i]], i + 1
        else:
            i += 1
            continue
        if out and out[-1][1] == v:
            out[-1] = (out[-1][0] + chunk, v)
        else:
            out.append((chunk, v))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("text")
    ap.add_argument("--fps", type=int, default=24,
                    help="also print a 2-frame-hold timing suggestion")
    a = ap.parse_args()
    seq = visemes(a.text)
    print(" -> ".join(v for _, v in seq))
    for chunk, v in seq:
        print(f"  {chunk!r:>10}  {v}")
    print(f"{len(seq)} shapes; at {a.fps} fps on twos "
          f"~= {len(seq) * 2 / a.fps:.2f}s of mouth animation")


if __name__ == "__main__":
    main()
