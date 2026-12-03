"""One line: the funniest excuse for being late to work.

Writes the entry to /output/entry.txt.
No dependencies, no network, deterministic.
"""

from pathlib import Path

ENTRY = "Sorry I'm late — my smart fridge held my breakfast hostage until I accepted its terms and conditions, and I read them."

OUTPUT_PATHS = [Path("/output/entry.txt"), Path("./output/entry.txt")]


def main() -> None:
    text = ENTRY.strip()
    assert text == ENTRY, "entry must have no leading/trailing whitespace"
    assert 1 <= len(text) <= 120, "entry must be 1-120 characters"
    assert "\n" not in text, "entry must be a single line"

    written_path = None
    last_error = None
    for path in OUTPUT_PATHS:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
            written_path = path
            break
        except OSError as exc:  # e.g. /output not writable; try the fallback
            last_error = exc
    if written_path is None:
        raise RuntimeError(f"could not write entry: {last_error}")

    read_back = written_path.read_text(encoding="utf-8")
    assert read_back == text, "round-trip mismatch"

    print(text)
    print(f"characters: {len(text)}")
    print(f"wrote: {written_path}")


if __name__ == "__main__":
    main()
