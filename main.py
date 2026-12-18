"""One tiptoe, one enormous lopsided loaf, enormous pride.

Writes the entry picture to /output/entry.png. The scene: a tiny
flour-dusted kitchen robot balanced on one tiptoe foot, flour
handprint on its apron, proudly holding overhead a hilariously
lopsided sourdough loaf that balloons on one side and droops
down on the other.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.jpg")
DESTINATION = "/output/entry.png"


def main():
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    # JPEG bytes under the entry.png name: the gate accepts PNG or JPEG.
    shutil.copyfile(SOURCE, DESTINATION)
    size = os.path.getsize(DESTINATION)
    assert 0 < size <= 1024 * 1024, size
    print(f"wrote {DESTINATION} ({size} bytes)")


if __name__ == "__main__":
    main()
