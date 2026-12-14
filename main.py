"""Write the one-line entry to /output/entry.txt."""

import os

TEXT = 'I said "almost done" on Tuesday when I meant "almost started," then spent two days making the headings look finished to protect the lie.'


def main():
    assert len(TEXT) <= 280
    assert "\n" not in TEXT
    assert "\r" not in TEXT
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
