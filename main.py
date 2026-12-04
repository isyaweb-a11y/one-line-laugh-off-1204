"""One funny line, whole on its own, written to /output/entry.txt."""

import os

LINE = (
    "My houseplant has heard me talk to myself so often "
    "it has started nodding along out of politeness."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
