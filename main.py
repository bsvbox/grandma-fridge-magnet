import os

ENTRY = "wifi password is on the fridge, under the magnet shaped like your grandfather. he still guards the leftovers, love."


def main() -> None:
    if not 1 <= len(ENTRY) <= 120 or "\n" in ENTRY:
        raise ValueError("entry must be one line of at most 120 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
