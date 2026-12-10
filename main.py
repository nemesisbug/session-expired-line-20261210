"""One-liner entry: your session has expired, rewritten."""

import os

ENTRY = "Your session has expired — for your security, we deleted your unsaved work, forgot you instantly, and now require the password you just proved you knew."


def _write(directory):
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


def main():
    try:
        _write("/output")
    except OSError:
        _write("output")
    print(ENTRY)


if __name__ == "__main__":
    main()
