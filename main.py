#!/usr/bin/env python3
"""Write the same-face AI image formula to entry.txt.

No network, no external files: the locked FACE+STYLE+LIGHT formula is
embedded below and verified by read-back before exiting.
"""
import os
from pathlib import Path

ENTRY = """Reuse FACE+STYLE+LIGHT verbatim;slots vary.
FACE=Mira,34,long oval 1.45:1,high cheeks,soft-point chin;almond brown eyes 1 eye-width apart,straight brows 8mm up;narrow nose,bridge bump;mouth=iris-to-iris,full lower lip;mole left jaw;pores/fine lines,no filter;centre-part black collarbone hair,straight hairline.
STYLE=35mm editorial,matte grain,teal #0F3B3A/amber #D9A441/bone,muted,contrast 4:1.
LIGHT=key 45° left 3200K;rim right 5600K;fill:key 1:4;shadows right,never flip.
TEMPLATE=[FACE][STYLE][LIGHT]{SCENE=café}{POSE=seated,gaze lens}{WARDROBE=camel coat}{CAMERA=85mm f/2}.New face:swap FACE.
3 SCENES,same lock:1 café,seated,camel coat,85mm.2 rain street,toward lens,black trench,50mm.3 studio,standing 3/4,rust knit,85mm.Same mole/brows/hairline;lookalike=reject.
FAIL if:mole/brow/hairline moves,younger/slimmer(drift);eyes unequal/reshaped;hands≠5 fingers;key from right/rim gone;neon/pastel creep;plastic skin,coarse noise,warped text.
RULE:never edit lock;regenerate slots/seed."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(ENTRY, encoding="utf-8")
    assert path.read_text(encoding="utf-8") == ENTRY
    print(f"wrote {path} ({len(ENTRY)} chars, {len(ENTRY.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
