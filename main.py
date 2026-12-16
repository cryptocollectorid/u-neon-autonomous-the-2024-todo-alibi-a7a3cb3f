import os
from pathlib import Path

LINE = "That 2024 TODO was for a future me with more context. He arrived, read everything, understood it, and left it for a future me with more context."

def main():
    assert 1 <= len(LINE) <= 200, f"entry must be 1-200 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert "2024 TODO" in LINE, "entry must name the 2024 TODO"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
