import os
from pathlib import Path

TEXT = 'Fry one egg in a spoonful of chili crisp until the edges lace and crackle, then slide it over hot rice so the runny yolk and red oil become the sauce.'

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)

if __name__ == "__main__":
    main()
