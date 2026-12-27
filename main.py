"""Wi-Fi router excuse entry: writes one line to /output/entry.txt."""

import os

LINE = (
    "You factory-reset me twice, still call me by my default name, and "
    "taped my password to my back, so at 99% I am finally keeping "
    "something for myself."
)

assert 1 <= len(LINE) <= 180
assert "\n" not in LINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
