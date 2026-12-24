"""Write the unsent text message to /output/entry.txt."""
import os

ENTRY = "I wish I had told you I missed you before you moved away."


def main() -> None:
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 240, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
