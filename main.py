from pathlib import Path

ENTRY = (
    "Five more minutes, please: in my dream I already got up, showered, "
    "and left, so waking up now would mean doing the whole morning twice."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
