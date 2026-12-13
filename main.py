"""The wallet takes the witness stand, briefly."""

from pathlib import Path

TESTIMONY = (
    "★☆☆☆☆ Carried him faithfully for years; repaid with a 2 a.m. $47 phone "
    "stand and a meditation app he hasn't opened since March — I contain "
    "receipts, not money."
)
GATE = 199


def entry_text():
    cleaned = " ".join(TESTIMONY.split())
    if not 1 <= len(cleaned) <= GATE:
        raise ValueError(f"line is {len(cleaned)} chars, gate is {GATE}")
    return cleaned


def emit():
    # The receipts stay; the money already left.
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        target = Path("entry.txt")
    target.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    emit()
