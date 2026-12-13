"""A worn-out wallet reviews the person emptying it."""

import os

ENTRY = "★☆☆☆☆ Carried him faithfully for years; repaid with a 2 a.m. $47 phone stand and a meditation app he hasn't opened since March — I contain receipts, not money."
MAX_CHARS = 199  # the gate accepts 1..199 characters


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
