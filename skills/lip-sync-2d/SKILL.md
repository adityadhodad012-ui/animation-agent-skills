---
name: lip-sync-2d
description: Lip-sync 2D characters to dialogue — viseme mouth shapes, phoneme timing, Hindi and English notes, and a practical per-line workflow. Use for talking characters, dubbing, or explainer narration.
---

# 2D Lip Sync

## Rules (in order)

1. **Sync to sound, not spelling.** Break the line into sounds
   (phonemes), map each to a mouth shape (viseme). Helper:
   `python3 scripts/viseme_map.py "Namaste doston"` gives a rough
   starting sequence — then refine by ear against the audio.
2. **8 mouth shapes cover almost everything.** Do not draw 30.
3. **Mouth leads audio by 1–2 frames.** Viewers forgive early mouth,
   never late mouth.
4. **Closed shapes (M/B/P) must actually close.** A missed lip closure
   is the most noticeable sync error there is.
5. **Act the line, not just the mouth.** Head nods, blinks and brows on
   stressed words sell dialogue more than perfect visemes.

## The 8 visemes

| Shape | Sounds | Mouth |
|---|---|---|
| REST | silence, pauses | relaxed closed/slight part |
| MBP | m, b, p | lips pressed shut |
| FV | f, v | top teeth on lower lip |
| OPEN | a, aa (father) | jaw dropped, wide open |
| E | e, ee, i (see) | wide, teeth near |
| O | o, oo (go, moon) | round, small opening |
| U | u, w (you, we) | tight round, pushed out |
| L | l, th, n, t, d | tongue visible / teeth touch |

## Workflow per line

1. Load audio, mark waveform peaks and silences.
2. Write the line, split into syllables, assign visemes.
3. Place MBP closures and OPEN vowels first — they anchor the line.
4. Fill consonants between anchors; hold vowels 2–4 frames.
5. Play at full speed, then half speed. Fix late mouths first.
6. Add blink (every 2–4 s, on phrase ends) and head motion last.

## Hindi dialogue notes

- Hindi is phonetic: spelling maps to sound far better than English,
  so text-based viseme mapping works well as a first pass.
- Aspirated sounds (ख, घ, छ, झ, ठ, ढ, थ, ध, फ, भ) use the same mouth
  as their unaspirated pair — aspiration is breath, not a new shape.
- Nasals (ं, ङ, ञ, ण, न, म): mouth follows the following consonant;
  म closes lips (MBP), न/ण use L shape.
- Long vowels (आ, ई, ऊ) hold the shape 1–2 frames longer than short.
- Retroflex ट/ड/ण: tongue curls back — in 2D, L shape reads fine.

## English dialogue notes

- Silent letters lie: "knight" = N + OPEN + T. Map by ear.
- Diphthongs (my, boy, go) are two shapes in sequence, quick glide.
- Unstressed syllables (the, a, -er) shrink toward REST/E — do not
  open fully for every syllable or the mouth flaps.

## Common mistakes

- **Mouth moving during silence** — return to REST in pauses; a closed
  mouth in a pause is correct, not lazy.
- **Every syllable same size** — stressed syllables open wider;
  unstressed ones barely move. Contrast is the acting.
- **Late closures on M/B/P** — shift the closed shape 1–2 frames early.
- **Chattering teeth** — switching E/L shapes every frame at 24 fps.
  Hold shapes minimum 2 frames (animate mouth on twos).
- **Syncing before final audio** — any re-record breaks everything.
  Lock voice first, sync last.
- **Perfect mouth, dead face** — no blinks/brows/head. Add performance.
