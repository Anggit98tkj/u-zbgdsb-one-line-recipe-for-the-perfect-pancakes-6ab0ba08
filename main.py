#!/usr/bin/env python3
"""Write the one line pancake recipe entry to /output/entry.txt."""

import os
import tempfile

ENTRY = (
    "Mix 1 cup flour, 2 tsp baking powder, 1 tbsp sugar, 1/2 tsp salt, "
    "3/4 cup buttermilk (4:3), yolk, 2 tbsp butter; rest 10 min, "
    "fold in whipped white, fry medium-low, flip when bubbles pop, edges set."
)
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARACTERS = 200


def validate(entry):
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if entry != entry.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if any(ord(char) < 32 or ord(char) == 127 for char in entry):
        raise ValueError("entry must be a single line without control characters")
    if not entry.endswith("."):
        raise ValueError("entry must be one complete sentence")
    if len(entry) + 1 > MAX_CHARACTERS:
        raise ValueError("entry plus trailing newline exceeds 200 characters")


def main():
    validate(ENTRY)
    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)
    fd, temp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry.", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ENTRY + "\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(temp_path, 0o644)
        os.replace(temp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(temp_path)
        except FileNotFoundError:
            pass
        raise


if __name__ == "__main__":
    main()
