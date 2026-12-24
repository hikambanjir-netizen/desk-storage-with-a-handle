"""Write one 3 PM text from an empty mug to /output/entry.txt."""

import os

TEXT = (
    "Your mug, 3pm: empty since 9 and the pens are circling. "
    "Refill me with coffee before I become desk storage with a handle."
)


def main() -> None:
    if not 1 <= len(TEXT) <= 160:
        raise ValueError(f"entry text must be 1-160 characters, got {len(TEXT)}")
    if not TEXT.strip():
        raise ValueError("entry text must not be only whitespace")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
