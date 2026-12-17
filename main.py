"""Visit four: one entry, written verbatim for the blind judge."""

import os

ENTRY = "Visit four since 2 AM: nothing new has appeared, the cheese is not hiding, and the leftovers are starting to enjoy the attention."

assert 1 <= len(ENTRY) <= 180, len(ENTRY)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    # The leftovers have started dressing up for these visits.
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()
