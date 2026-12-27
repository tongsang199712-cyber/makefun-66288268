"""The coffee machine explains Monday."""

import os

LINE = (
    "I am not slow; I am giving your Monday the same respect you "
    "gave my descaling light since March."
)


def main() -> None:
    assert LINE.strip()
    assert "\n" not in LINE
    assert len(LINE) <= 160, f"{len(LINE)} characters exceeds 160"

    out = "/output" if os.path.exists("/output") else "output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
