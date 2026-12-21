"""One-line call: AI stocks over Bitcoin for the next twelve months."""

import hashlib
import os

EXPECTED_BYTES = 158
EXPECTED_SHA256 = "a119d1414814dda4f76f5c983bbdc253b1f72a6f811e66bc1679f5921db2bddd"

LINE = (
    "AI stocks will outperform Bitcoin over the next 12 months: models get "
    "cheaper to run and dearer to live without, while Bitcoin only gets "
    "dearer to believe in."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180
    assert "AI stocks" in LINE and "Bitcoin" in LINE
    payload = LINE.encode("utf-8")
    assert len(payload) == EXPECTED_BYTES
    assert hashlib.sha256(payload).hexdigest() == EXPECTED_SHA256
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
