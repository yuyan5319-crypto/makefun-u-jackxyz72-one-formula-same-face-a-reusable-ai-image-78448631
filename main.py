#!/usr/bin/env python3
"""Write one reusable AI image formula to entry.txt."""
import os
from pathlib import Path

ENTRY = """SAME FACE FORMULA - Mara Vale
FACE LOCK (fixed): 34, oval face, wide-set hazel eyes, straight dark brows, narrow nose bridge, fuller lower lip, mole left cheek, warm-olive skin, visible pores, black centre-part bob, widow's peak.
STYLE+LIGHT LOCK: matte gouache, ink outlines, teal/ochre/rust/cream only, soft grain, no gloss; warm 3200K key upper-left 45deg, cool teal fill, thin cream rim right, medium contrast, shadows lower-right.
TEMPLATE: [FACE]+[STYLE+LIGHT], {scene=rainy tram stop}, {pose=three-quarter, chin level}, {wardrobe=mustard coat}, {camera=50mm eye-level medium}, no beauty filter. Change only {}; new character: replace FACE once, keep rest.
SCENES: 1) Mara, mustard coat, rainy tram stop, umbrella down. 2) Same face/bob/mole, teal kitchen, chipped mug. 3) Same face, rust rooftop dusk, kite string.
CHECK (fail=regenerate): wide hazel eyes? mole left? centre-part bob? key upper-left warm, rim right? 4 colours only? 5 fingers, no extra limbs? matte grain, no plastic skin?
"""


def main() -> None:
    text = ENTRY.strip()
    if not text:
        raise ValueError("entry is empty")
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry length {len(text)} outside 1-1000")
    # Self-check: every required formula section must be present.
    for marker in ("FACE LOCK", "STYLE+LIGHT LOCK", "TEMPLATE:", "SCENES:", "CHECK"):
        if marker not in text:
            raise ValueError(f"missing section {marker}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(text + "\n", encoding="utf-8")
    read_back = path.read_text(encoding="utf-8").strip()
    if read_back != text:
        raise ValueError("read-back mismatch")
    if not 1 <= len(read_back) <= 1000:
        raise ValueError("read-back length outside gate")
    print(f"wrote {path} ({len(read_back)} chars)")


if __name__ == "__main__":
    main()
