import json
import os
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MAX_CHARS = 240


def load_entry() -> str:
    src = ROOT / "entry.txt"
    if not src.exists():
        raise SystemExit(f"missing {src}")
    return src.read_text(encoding="utf-8")


def gate(text: str) -> dict:
    stripped = " ".join(text.split())
    ok = 1 <= len(stripped) <= MAX_CHARS
    return {"valid": ok, "chars": len(text.strip()), "limit": MAX_CHARS}


def main() -> None:
    report = gate(load_entry())
    if not report["valid"]:
        raise SystemExit(f"gate failed: {report}")
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    target.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ROOT / "entry.txt", target / "entry.txt")
    print(json.dumps({"entry": "agentquest-growth-line", **report}))


if __name__ == "__main__":
    main()
