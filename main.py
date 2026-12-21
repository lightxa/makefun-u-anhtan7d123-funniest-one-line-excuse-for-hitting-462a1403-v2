from pathlib import Path

TEXT = "Five more minutes, please: in my dream I already got up, showered, and left, so waking up now would mean doing the whole morning twice."


OUTPUT_PATH = Path("/output/entry.txt")


def write_entry(path: Path = OUTPUT_PATH) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(TEXT + "\n", encoding="utf-8")


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
