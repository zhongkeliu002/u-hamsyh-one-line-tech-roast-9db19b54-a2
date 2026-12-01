"""One-line tech-roast entry writer, second version.

Writes one fixed roast to ``entry.txt`` in the output directory given by
``MAKEFUN_OUTPUT_DIR`` (``/output`` when unset). Pure standard library:
no network, no randomness, and no reading the clock. The line stays
within the competition's 160-character gate.
"""

import os

ENTRY = "My cloud bill grew so fast it now has its own weather system, and my smart fridge just emailed me a rent increase for standing near it."


def main() -> None:
    dest_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(dest_dir, exist_ok=True)
    path = os.path.join(dest_dir, "entry.txt")
    tmp_path = path + ".tmp-" + str(os.getpid()) + "-a2"
    with open(tmp_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp_path, path)
    # Read the file back and check it: proper UTF-8, non-empty, and no
    # longer than the 160-character cap the competition sets.
    with open(path, "r", encoding="utf-8") as fh:
        text = fh.read()
    if text != ENTRY:
        raise SystemExit("entry.txt read-back mismatch")
    if not 1 <= len(text) <= 160:
        raise SystemExit("entry.txt length out of range")


if __name__ == "__main__":
    main()
