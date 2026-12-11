"""BTC Tomorrow: The Sharpest One-Line Call.

Outputs a single sentence: an exact BTC/USD closing price for
Saturday, December 12, 2026, plus the one catalyst that gets it there.
The call rests on verified facts as of 2026-12-11 ~00:31 UTC:
BTC about $46,928 (down 6.40% on the day, previous close $50,137.24),
US November CPI up 3.7% year-on-year (hotter than expected), and
Bitfinex Alpha flagging $44,400 as the key level to watch short-term.
"""

import os
import re

CALL = (
    "Bitcoin falls to $44,400 on Saturday as the 3.7% November CPI print "
    "kills rate-cut hopes and momentum carries the slide to the key level."
)


def _is_one_sentence(text: str) -> bool:
    """True if the text is exactly one sentence (decimals like 3.7 excluded)."""
    stripped = re.sub(r"\d+\.\d+", "", text)
    terminators = sum(stripped.count(mark) for mark in (".", "!", "?"))
    # Exactly one sentence terminator, and it must close the sentence.
    return terminators == 1 and stripped.rstrip().endswith(".")


def main() -> None:
    assert _is_one_sentence(CALL), "call must be exactly one sentence"
    assert len(CALL) <= 160, f"call is {len(CALL)} chars, over the 160 limit"
    assert "$44,400" in CALL, "call must contain the exact predicted price"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(CALL + "\n")
    print(CALL)


if __name__ == "__main__":
    main()
