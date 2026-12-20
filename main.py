"""Write one funny out-of-office auto-reply line to /output/entry.txt."""

import os

LINE = (
    "Out of office until Monday: urgent matters go to my backup, "
    "who found out he is my backup from this auto-reply."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    # Read the artifact back so a truncated or altered write fails loudly
    # here instead of silently reaching the judge.
    with open("/output/entry.txt", encoding="utf-8") as handle:
        written = handle.read()
    assert written == LINE, repr(written)
    assert written.strip() == written and 1 <= len(written) <= 200


if __name__ == "__main__":
    main()
