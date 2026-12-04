#!/usr/bin/env python3
"""Entry program for make.fun bounty
u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6
("Cerita Pendek Terbaik untuk Animasi AI").

Writes one short story (at most 1000 characters) to /output/entry.txt.
The story was drafted in 10 candidates, picked by a proxy-judge
tournament, and polished: "Perahu dari Pintu" (770 characters).
"""

import os
import sys

# The winning story. Also shipped as story.txt next to this file;
# the file is the source of truth and this constant is the fallback.
STORY = (
    "Banjir datang setiap tahun ke kampung Bimo, dan setiap tahun air "
    "mengambil satu rumah. Tahun ini Bimo, sembilan tahun, mengumpulkan "
    "pintu-pintu rumah yang ditinggalkan: pintu biru Bu RT, pintu merah "
    "rumah kosong di ujung gang, pintu kayu jati yang beratnya dua kali "
    "tubuhnya. Ia mengikatnya dengan tali rafia menjadi rakit. Ketika air "
    "naik setinggi dada, Bimo mendayung dari rumah ke rumah, mengangkut "
    "nenek, kucing, dan satu karung beras. Di rumah terakhir, hanya "
    "tersisa satu pintu \u2014 pintu rumahnya sendiri. Bimo menatap ayahnya. "
    "Ayah mengangguk dan melepas engsel terakhir. \"Rumah bisa dibangun "
    "lagi,\" katanya. \"Tapi tetangga cuma sekali.\" Rakit itu mengapung, "
    "penuh orang, dan di atas air yang menelan kampung, pintu-pintu yang "
    "dulu menutup rumah kini menjadi rumah."
)


def load_story():
    """Read story.txt beside this file; fall back to the embedded text."""
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "story.txt")
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()
        # story.txt ends with a single trailing newline for editors;
        # the entry itself carries no trailing newline.
        return text.rstrip("\n")
    return STORY


def validate(story):
    """Enforce the bounty gate: UTF-8 text, 1-1000 chars, not only whitespace."""
    if not isinstance(story, str) or not story.strip():
        raise SystemExit("error: story is empty or only whitespace")
    if len(story) > 1000:
        raise SystemExit(f"error: story is {len(story)} chars, over the 1000 limit")
    story.encode("utf-8")  # raises if not encodable
    return story


def main():
    story = validate(load_story())
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(story)
    os.chmod(out_path, 0o644)
    # Read back and confirm exactly what the gate will see.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != story:
        raise SystemExit("error: round-trip mismatch on entry.txt")
    print(f"wrote {out_path}: {len(story)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
