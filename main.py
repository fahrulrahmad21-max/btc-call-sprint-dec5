"""Rapid BTC Call Sprint entry: one committed Bitcoin price call, <=160 chars."""

# Named parts of the single-sentence call, joined with em dashes.
CALL_DIRECTION = "Bitcoin bounces to $48,500 by Sunday"
CALL_REASON = "oversold after a 13% flush, shorts cover into the weekend"
CALL_CAVEAT = "then fades; $46,000 was capitulation, not a trend."

LINE = " — ".join([CALL_DIRECTION, CALL_REASON, CALL_CAVEAT])

MAX_CHARS = 160


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, must be 1-{MAX_CHARS}"
    assert LINE.strip() == LINE and LINE.strip(), "entry must not be blank or padded"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
