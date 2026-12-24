"""Write the unsent text message to /output/entry.txt."""
import os

ENTRY = "How have you been? I mean, I miss you."


def main() -> None:
    assert 1 <= len(ENTRY) <= 240, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
