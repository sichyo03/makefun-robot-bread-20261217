"""Rose on One Side Only - one-image entry.

A tiny flour-dusted kitchen robot on tiptoe proudly holds overhead a
hilariously lopsided sourdough boule: bold scored slash ear, left half
ballooned tall, right half collapsed lower and flatter, steam curling.
The picture itself is entry.jpg (1024x1024).
"""

from pathlib import Path

ENTRY_IMAGE = Path(__file__).with_name("entry.jpg")
TITLE = "Rose on One Side Only"


def describe() -> str:
    # Report the image size so a missing or oversized entry.jpg is obvious.
    size = ENTRY_IMAGE.stat().st_size if ENTRY_IMAGE.exists() else 0
    return f"{TITLE}: {ENTRY_IMAGE.name} ({size} bytes)"


if __name__ == "__main__":
    print(describe())
