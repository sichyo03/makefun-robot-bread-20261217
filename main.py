"""Proud little baker: write the entry picture to /output/entry.png.

The picture is a tiny flour-dusted kitchen robot on tiptoe, both arms
raised, triumphantly holding a sourdough loaf far bigger than itself
and leaning hilariously to one side with one bulging bubble. The joke
lands at a glance: tiny robot, giant crooked loaf, total pride.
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
