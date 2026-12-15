"""Write one late excuse to the make.fun entry file."""
import os
from pathlib import Path

LINE = "Running late: gave one tourist directions and now 14 of them are following me. I've started doing facts."


def output_path() -> Path:
    if os.environ.get("ENTRY_OUTPUT"):
        return Path(os.environ["ENTRY_OUTPUT"])
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
