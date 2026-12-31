"""Bus drove past one line, 143 of 200 characters (make.fun entry)."""

import os

ENTRY = "I logged you at the Elm Street stop at 7:48, Dana, waving with the hand holding your coffee, so I filed it under applause and kept my schedule."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
