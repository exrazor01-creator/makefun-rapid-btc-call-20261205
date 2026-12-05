"""Rapid BTC Call Sprint: one tight line on where Bitcoin goes next.

Writes one 160-character-max forecast to /output/entry.txt.
Pure stdlib, deterministic: no network, no randomness, no input files.

Call: BTC $48,000 by 21:00 WIB, 5 Dec 2026.
Reasoning: the -16% flush to $42,000 with RSI at 14 is capitulation;
$3.6B of liquidations flushed the weak hands, so the snap-back
reclaims $48,000 first.
"""

import os

FORECAST = (
    "BTC $48,000 by 21:00 WIB, 5 Dec: the -16% flush to $42,000 on RSI 14 "
    "is capitulation \u2014 $3.6B liquidations flushed weak hands, so the "
    "bounce reclaims $48,000."
)


def verify() -> None:
    """Re-read the written file and confirm it holds the call and the hour."""
    with open("/output/entry.txt", encoding="utf-8") as f:
        text = f.read()
    assert "$48,000" in text, "entry must name the $48,000 call"
    assert "21:00 WIB" in text, "entry must name the 21:00 WIB target hour"
    assert "RSI 14" in text, "entry must name the RSI 14 signal"
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, must be 1-160"
    print(f"Verified /output/entry.txt: {len(text)} chars, call $48,000 present")


def main() -> None:
    text = FORECAST
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, must be 1-160"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text)} chars)")
    verify()


if __name__ == "__main__":
    main()
