#!/usr/bin/env python3
"""Lock the Character, Lock the Look — one reusable AI-video formula.

Writes the formula as UTF-8 text to /output/entry.txt, falling back to
./output/entry.txt when /output is not writable. Stdlib only, no network,
fully deterministic: every run emits byte-identical output.
"""

import os
import sys

# The formula is assembled from numbered blocks so each judging area
# (character, continuity, sound, finish, reuse) stays visible and the
# total length can be audited block by block.
BLOCKS = [
    "LOCK-LOOK FORMULA: swap[slots],keep locks",
    "1 BIBLE Milo[name]: round face,left-cheek mole,messy teal bob,amber "
    "eyes,3.5-head; hoodie#E8A812,scarf#C1272D,navy shorts,brass-key "
    "pendant. Verbatim/shot.",
    "2 REFS front/side/back/3-4+6 faces(neutral/joy/sad/angry/shock/"
    "blink)+4 poses+wardrobe/props,plain bg,seed42; pick3 refs,"
    "ref/LoRA wt.75-.85.",
    "3 SHOT '[anchors],[action/emotion],[35mm eye-level MS],[soft "
    "light],[flat2D clean line] seed42 ref.8 --neg extra fingers,"
    "outfit/face change,text,blur' 1 change/shot;reuse bg/props/"
    "palette;match-cut eyeline/action;6f dissolve=time-skip.",
    "4 VOICE 60s sample,profile pitch+2st,145wpm,stab.65,sim.85; "
    "<=12 words/4s,.3s pauses; VO first,lip-sync-80ms,check plosives.",
    "5 SOUND amb.-28LUFS,music-18LUFS duck-6dB under VO,SFX on action "
    "frame,master-14LUFS/-1dBTP.",
    "6 FINISH upscale2x1080x1920,24->48fps interp,denoise/deflicker; "
    "drift:seed+-1/ref+.05,flicker:temporal denoise,lip-off:shift40ms,"
    "voice:regen profile; H.264 CRF16 yuv420p AAC192k; reject "
    "anchors!=bible.",
]

ENTRY = "\n".join(BLOCKS)


def validate(text):
    """Guard the contract: 1-1000 chars, not whitespace-only."""
    if not text.strip():
        raise ValueError("entry is whitespace only")
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry length {len(text)} outside 1..1000")
    return text


def write_entry(text):
    """Write to /output/entry.txt, else ./output/entry.txt."""
    for directory in ("/output", os.path.join(".", "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text)
            return path
        except OSError:
            continue
    raise OSError("no writable output directory")


def main():
    text = validate(ENTRY)
    path = write_entry(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
