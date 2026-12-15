"""Lock the Character, Lock the Look — a one-line consistency formula.

The contest asks for a dense, practical recipe that keeps an original
animated character identical from shot to shot.  Mina Vale is invented
for this entry; the formula packs her identity anchors, a reference
sheet step, a reusable shot template, continuity rules, a sound plan,
and a QC loop into a single line of at most 1000 characters.
"""

import os
import re

# The five numbered stages, kept as separate fragments so each stage can
# be audited on its own before they are joined into the final line.
IDENTITY = (
    "CHARACTER LOCK — Mina Vale, 9: chin-length teal bob, white streak "
    "(left), amber eyes, freckle triangle (left cheek), mustard "
    "raincoat, red boots, navy satchel; 3.5 heads, gap-tooth smile. "
    "#0E7C86/#E8A317/#C0392B/#1B2A4A."
)
STAGE_REF_SHEET = (
    "1) REF SHEET: front/side/back/three-quarter, 6 expressions, "
    "hand+boot close-ups; attach as refs to every generation."
)
STAGE_SHOT = (
    "2) SHOT TEMPLATE: [anchors verbatim]+[action]+[lens/angle/move]"
    "+[set+light]+[soft gouache, thick outlines, 24fps]; negative: no "
    "redesign, extra fingers, outfit/palette drift, text."
)
STAGE_CONTINUITY = (
    "3) CONTINUITY: fixed seed + LoRA/adapter if supported; "
    "wardrobe/prop/background bible; match eyelines/screen direction; "
    "last frame of a clip = first keyframe of next."
)
STAGE_SOUND = (
    "4) SOUND: one voice (bright alto, slight lisp), guide track "
    "first, lip-sync to phonemes, room tone, music ducked 12dB under "
    "dialogue, SFX per prop."
)
STAGE_QC = (
    "5) QC/FIX: freeze-frame vs ref sheet (face/hair/coat/boots), "
    "deflicker, interpolate, upscale last, export 1080p24; fix drift "
    "from refs, never adjectives alone."
)

FRAGMENTS = (
    IDENTITY,
    STAGE_REF_SHEET,
    STAGE_SHOT,
    STAGE_CONTINUITY,
    STAGE_SOUND,
    STAGE_QC,
)

# Anchors that must survive any future edit of the formula.
REQUIRED_ANCHORS = (
    "Mina Vale",
    "teal bob",
    "freckle triangle",
    "mustard raincoat",
    "red boots",
    "REF SHEET",
    "SHOT TEMPLATE",
    "CONTINUITY",
    "lip-sync",
    "QC/FIX",
)

MAX_CHARS = 1000


def assemble_formula():
    """Join the identity block and the five stages into one line."""
    return " ".join(FRAGMENTS)


def audit_formula(text):
    """Check the contest constraints before anything is written."""
    if "\n" in text or "\r" in text:
        raise ValueError("formula must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"formula is {len(text)} chars, limit {MAX_CHARS}")
    missing = [a for a in REQUIRED_ANCHORS if a not in text]
    if missing:
        raise ValueError(f"missing anchors: {missing}")
    for stage in ("1)", "2)", "3)", "4)", "5)"):
        if stage not in text:
            raise ValueError(f"numbered stage {stage} is absent")
    # The palette is part of Mina's identity: exactly four hex swatches,
    # and no accidental double spaces from joining the fragments.
    swatches = re.findall(r"#[0-9A-F]{6}\b", text)
    if len(swatches) != 4:
        raise ValueError(f"expected 4 palette swatches, found {swatches}")
    if "  " in text or text != text.strip():
        raise ValueError("formula has stray whitespace")
    return text


def emit(text):
    """Write to /output/entry.txt, falling back to the working directory."""
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)


def main():
    formula = audit_formula(assemble_formula())
    emit(formula)
    print(f"wrote {len(formula)}-character character-lock formula")


if __name__ == "__main__":
    main()
