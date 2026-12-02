import json
import os
from pathlib import Path

PITCH_CEILING = 199

class PitchError(Exception):
    pass

def read_pitch():
    p = Path(__file__).resolve().parent / "entry.txt"
    raw = p.read_bytes().decode("utf-8")
    return raw.strip()

def count_letters(text):
    i = 0
    n = 0
    while i < len(text):
        if text[i].strip():
            n += 1
        i += 1
    return n

def park(text):
    zone = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    zone.mkdir(parents=True, exist_ok=True)
    (zone / "entry.txt").write_text(text + "\n", encoding="utf-8")

pitch = read_pitch()
if not pitch:
    raise PitchError("no pitch found")
size = count_letters(pitch)
if size > PITCH_CEILING:
    raise PitchError("pitch over ceiling")
park(pitch)
print(json.dumps({"accepted": True, "pitch_chars": len(pitch), "limit": PITCH_CEILING, "batch": "peng-r2-1202"}))
