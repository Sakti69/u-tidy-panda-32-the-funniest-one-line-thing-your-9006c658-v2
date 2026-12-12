#!/usr/bin/env python3
import pathlib

# Dying-laptop last words, revised: the good-news/bad-news frame lands the
# joke immediately, "3 a.m." keeps the history specific, and "just synced"
# is the laptop's own verb turning its death into the owner's problem.
LINE = (
    "Good news: I'm dying. Bad news: "
    "your 3 a.m. history just synced."
)
OUTPUT_PATH = pathlib.Path("/output/entry.txt")


def emit_line() -> None:
    # Gate: UTF-8 text, 1-120 characters, not only white space, one line.
    assert 1 <= len(LINE) <= 120
    assert LINE.strip()
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE.encode("utf-8").decode("utf-8") == LINE
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    emit_line()
