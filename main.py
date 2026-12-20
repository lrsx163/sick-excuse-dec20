import os

# Gate: /output/entry.txt must be UTF-8, 1-160 characters, one line.
# This entry is 113 characters with no trailing newline.
ENTRY = "Sorry, I can't come in — my immune system quit without notice and left a sticky note on my forehead: 'Good luck.'"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
