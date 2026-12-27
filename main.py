"""One image: the cat who definitely didn't touch the sofa.

Writes the single entry image to /output/entry.png. The picture shows an
orange tabby sitting beside a teal sofa, wearing a face of complete
innocence (stuffing on its head and all), while the sofa behind it is
shredded: claw tears, bursting stuffing, a cat-shaped dent, a toppled
cushion and fur everywhere. The cushion tells one story; the cat's face
tells another.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    # The gate wants one whole PNG/JPEG, at most 1 MiB, 1024x1024:
    # entry.jpg is exactly that, so copy its bytes out unchanged.
    source = os.path.join(HERE, "entry.jpg")
    size = os.path.getsize(source)
    assert 0 < size <= 1024 * 1024, size
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")
    print(f"wrote /output/entry.png ({size} bytes)")


if __name__ == "__main__":
    main()
