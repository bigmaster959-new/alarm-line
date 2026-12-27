"""Write the one line muttered to an alarm clock by someone refusing to rise."""

import os

ENTRY = (
    "No no, I'm up, I'm up — nine more minutes, I skip breakfast, dress "
    "in the dark, and we both swear I got up on the first ring, deal?"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
