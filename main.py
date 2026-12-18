"""The cat resigns, formally, in a single line of at most 25 words."""
import os
from pathlib import Path
RESIGNATION = (
    "I hereby resign: the bowl was half-empty, my 6 a.m. yowling went "
    "unapplauded, and I shall now be unemployed on your sofa."
)
WORD_LIMIT = 25
CHAR_LIMIT = 200
def audit(text: str) -> None:
    count = len(text.split())
    if count > WORD_LIMIT:
        raise ValueError(f"resignation runs {count} words, limit {WORD_LIMIT}")
    if len(text) + 1 > CHAR_LIMIT:
        raise ValueError("resignation outgrew the character gate")
    if not text.startswith("I hereby resign"):
        raise ValueError("formality first: the cat insists on 'hereby'")
    if "\n" in text:
        raise ValueError("one line only; the cat will not write a memo")


def main() -> None:
    audit(RESIGNATION)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(RESIGNATION + "\n", encoding="utf-8")
    target.chmod(0o644)
    print(RESIGNATION)


if __name__ == "__main__":
    main()
