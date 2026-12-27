"""The coffee machine offers its Monday excuse."""

from pathlib import Path

LINE = (
    "I'm not broken; I'm just returning the respect you showed my "
    "descaling light — ignored since March, now it's Monday's turn."
)
MAX_CHARS = 160


def main() -> None:
    assert LINE.strip() == LINE, "line must not have surrounding whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, over {MAX_CHARS}"

    output_dir = Path("/output") if Path("/output").exists() else Path("output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"{LINE} ({len(LINE)}/{MAX_CHARS} chars)")


if __name__ == "__main__":
    main()
