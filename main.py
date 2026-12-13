from pathlib import Path

LINE = (
    "In my defense, only 12 lines print hello world — the other 388 are "
    "so we can disable the greeting in production without a code change."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
