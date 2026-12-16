"""Write one funny excuse for hitting snooze to /output/entry.txt."""

import os

LINE = (
    "My bed finally believes in me; getting up now would be a betrayal, "
    "so nine more minutes to let it down gently."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        # Fallback for local runs where /output is not writable.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
