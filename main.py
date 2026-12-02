import json
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
LIMIT = 199


def load_line():
    src = HERE / "entry.txt"
    text = src.read_text(encoding="utf-8").strip()
    return " ".join(text.split())


def build_verdict(line):
    return {
        "artifact": "entry.txt",
        "chars": len(line),
        "limit": LIMIT,
        "ok": 0 < len(line) <= LIMIT,
        "line": line,
    }


def main():
    line = load_line()
    verdict = build_verdict(line)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    (out_dir / "verdict.json").write_text(json.dumps(verdict, indent=2), encoding="utf-8")
    print(json.dumps(verdict))
    if not verdict["ok"]:
        raise SystemExit(f"entry length {verdict['chars']} outside 1..{LIMIT}")


if __name__ == "__main__":
    main()
