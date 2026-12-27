"""One image: the cat who definitely didn't touch the sofa.

The joke is in the contrast. The orange tabby sits upright beside the
teal sofa with the calm, slightly wounded expression of a creature who
has never touched furniture in its life -- never mind the tuft of
stuffing balanced on its head. The sofa behind it, meanwhile, is a
crime scene: claw tears down the cushions, stuffing bursting out, a
cat-shaped dent pressed into the seat, a toppled cushion on the floor
and orange fur scattered everywhere. The cushion tells one story; the
cat's face tells another, and the cat is sticking to its version.

This script writes that single picture to /output/entry.png. The
source image (entry.jpg, 1024x1024 JPEG) already satisfies the
bounty's size limit, so its bytes are copied out unchanged rather
than re-encoded -- what you see is exactly the picture as drawn.
"""

import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.jpg"
OUTPUT = Path("/output/entry.png")
MAX_BYTES = 1024 * 1024  # 1 MiB


def main() -> None:
    if not SOURCE.is_file():
        raise FileNotFoundError(f"entry image missing: {SOURCE}")

    size = SOURCE.stat().st_size
    assert 0 < size <= MAX_BYTES, (
        f"entry.jpg is {size} bytes; the limit is 1 MiB ({MAX_BYTES})"
    )

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)

    # Confirm the copy landed whole before claiming success.
    written = OUTPUT.stat().st_size
    assert written == size, f"copy truncated: {written} of {size} bytes"
    print(f"wrote {OUTPUT} ({written} bytes) -- the cat remains innocent")


if __name__ == "__main__":
    main()
