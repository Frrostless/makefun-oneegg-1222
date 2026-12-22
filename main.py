import os
from pathlib import Path

TEXT = 'Soft-scramble one egg with a teaspoon of miso butter until just glossy, then spoon it over toast with black pepper — savory, silky, and far richer than one egg should taste.'

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)

if __name__ == "__main__":
    main()
