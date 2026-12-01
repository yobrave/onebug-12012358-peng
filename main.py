from __future__ import annotations

import json
import os
from pathlib import Path

BOUNTY = "u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624"
CEILING = 199
STAMP = "peng-12012358"


def load_pitch() -> str:
    here = Path(__file__).resolve().parent
    raw = (here / "entry.txt").read_bytes().decode("utf-8")
    chunks = [c.strip() for c in raw.splitlines() if c.strip()]
    return chunks[0] if chunks else ""


def main() -> None:
    pitch = load_pitch()
    size = len(pitch)
    healthy = 0 < size <= CEILING
    receipt = {"bounty": BOUNTY, "chars": size, "limit": CEILING, "ok": healthy}
    receipt["stamp"] = STAMP
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    dest.mkdir(parents=True, exist_ok=True)
    if healthy:
        (dest / "entry.txt").write_bytes((pitch + "\n").encode("utf-8"))
    print(json.dumps(receipt))


if __name__ == "__main__":
    main()
