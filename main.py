"""One excuse for being late, delivered deadpan.

A toddler hid the keys, the dog found them first, and the dog
understands leverage better than most landlords.
"""

import os

ENTRY = "Sorry I'm late — my neighbor's toddler hid my keys in the dog's bed, and the dog charged me one sausage to negotiate their release."
MAX_CHARS = 200  # the gate accepts 1..200 characters


def entry_text():
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, "entry must fit the gate"
    return text


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()
