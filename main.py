"""Wi-Fi Password Punchline Sprint entry.

Writes one deterministic one-liner about Wi-Fi passwords to
/output/entry.txt, falling back to ./entry.txt when /output is
not writable (local runs).
"""

import os

ENTRY = (
    "Our Wi-Fi password is 'askdad'. Dad doesn't know it either, "
    "but he'd rather die than admit it in front of guests."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry length {len(text)} outside 1-140"
    assert text.strip(), "entry must not be only whitespace"

    out_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        out_path = os.path.join(os.getcwd(), "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")

    print(f"wrote {len(text)} chars to {out_path}")


if __name__ == "__main__":
    main()
