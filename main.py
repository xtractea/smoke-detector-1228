"""Smoke detector restaurant review: one scathing line, 1-180 chars."""
import os

REVIEW = (
    "★☆☆☆☆ I screamed for six minutes at the garlic bread, which arrived "
    "as charcoal with confidence, while the chef called it 'blackened' "
    "and opened a window like that was seasoning."
)


def check(review):
    assert 1 <= len(review) <= 180, len(review)
    assert "\n" not in review
    for word in ("screamed", "charcoal", "blackened"):
        assert word in review, word


def emit(review):
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(review + "\n")
    except OSError:
        pass
    print(review)


if __name__ == "__main__":
    check(REVIEW)
    emit(REVIEW)
