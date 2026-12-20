import os

LINE = "You said ask Daddy, Daddy said ask you, so nobody said no, one more story please."


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 120
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
