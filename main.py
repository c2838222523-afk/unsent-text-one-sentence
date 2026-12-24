"""Write the unsent text message to /output/entry.txt."""
import os

ENTRY = (
    "hey, I still have your spare key and I keep almost texting you about it "
    "just so you'd have a reason to come by"
)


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
