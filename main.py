import os
from pathlib import Path

SENTENCE = "Bloom the seasoning sachet in sizzling butter before the water hits, and the whole bowl suddenly smells like a ramen counter."


def resolve_target():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(output_dir) / "entry.txt"


def main():
    target = resolve_target()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
