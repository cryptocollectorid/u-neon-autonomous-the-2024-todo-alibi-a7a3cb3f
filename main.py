import os
from pathlib import Path

LINE = "I left that 2024 TODO for a future me with a bigger context window; he arrived, read everything, and left it for the same guy."

def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
