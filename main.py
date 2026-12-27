"""Write the pillow's one-line complaint to /output/entry.txt."""

import os

ENTRY = (
    "After 4,000 nights of thumb-sucking, wash me by Friday, Marcus, "
    "or I tell your mother the drool stain on my yellow corner has a name: Greg."
)


def validate(text):
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if "\n" in text or text.strip() != text:
        raise ValueError("entry must be a single trimmed line")
    terminators = sum(text.count(mark) for mark in ".!?")
    if terminators != 1 or text[-1] not in ".!?":
        raise ValueError("entry must be exactly one sentence")
    lowered = text.lower()
    if "http" in lowered or "www." in lowered or "@" in text:
        raise ValueError("entry must not contain links or handles")
    if any(ord(char) < 32 for char in text):
        raise ValueError("entry must not contain control characters")


def output_path():
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def main():
    validate(ENTRY)
    path = output_path()
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.replace(tmp_path, path)
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
