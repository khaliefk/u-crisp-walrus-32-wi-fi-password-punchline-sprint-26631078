"""Wi-Fi Password Punchline Sprint: write the one-line entry.

The sprint asks for a single funny line about Wi-Fi passwords,
at most 140 characters. This script stores that line, checks it
fits the gate, then writes it to /output/entry.txt. When /output
cannot be created or written (plain local run), it falls back to
./entry.txt in the current working directory.
"""

import os

# Sprint gate: the entry may use at most 140 characters.
MAX_LEN = 140

# The entry: 77 characters, one line, no trailing spaces.
# Setup: twenty minutes of arrow-key typing on a TV remote.
# Punchline: after all that effort, the password is 'easy123'.
ENTRY = "Typing our Wi-Fi password with the TV remote took 20 minutes. It's 'easy123'."


def check_entry(text: str) -> None:
    """Enforce the sprint gate before anything is written."""
    # Exactly one line: no newline characters allowed.
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    # Length gate from the brief: 1 to MAX_LEN characters.
    assert 1 <= len(text) <= MAX_LEN, f"entry length {len(text)} outside 1-{MAX_LEN}"
    # A line of spaces would pass the length check, so reject it.
    assert text.strip() == text and text.strip(), "entry must be trimmed text"


def write_entry(text: str) -> str:
    """Write text plus a newline; return the path actually used."""
    # Preferred location inside the judging container.
    preferred = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(preferred, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
        return preferred
    except OSError:
        # Local fallback: same file name beside the script run.
        fallback = os.path.join(os.getcwd(), "entry.txt")
        with open(fallback, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
        return fallback


def main() -> None:
    # Validate first so a bad edit fails loudly, never silently.
    check_entry(ENTRY)
    # Deterministic: same constant in, same bytes out, every run.
    path = write_entry(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
