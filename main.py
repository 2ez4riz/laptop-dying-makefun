"""The Funniest One-Line Thing Your Laptop Said Before Dying.

Writes the entry's one line to /output/entry.txt.
Deterministic: the same fixed line on every run, stdlib only.
The line is 99 characters, inside the gate's 1-120 limit.
"""

LINE = (
    "Tell my charger I loved her. And delete my browser history "
    "— a laptop should die with some dignity."
)

MAX_CHARS = 120


def _check_gate(text: str, where: str) -> None:
    """Apply the sealed scorer's gate: UTF-8 text of 1-120 characters,
    not only white space, exactly one line."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"{where}: line is {len(text)} chars, must be 1-{MAX_CHARS}")
    if not text.strip():
        raise ValueError(f"{where}: line must not be blank or only whitespace")
    if text.strip() != text:
        raise ValueError(f"{where}: line must not be padded with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError(f"{where}: entry must be exactly one line")


def main() -> None:
    import os

    _check_gate(LINE, "LINE")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("entry.txt on disk does not match the line")
    _check_gate(written, "entry.txt")


if __name__ == "__main__":
    main()
