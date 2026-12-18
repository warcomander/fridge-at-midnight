"""Expiry Date Advice.

Writes the one-sentence take on opening the fridge at midnight: the
narrator does not eat the yogurt or throw it away, but negotiates with
it, treating its expiry date as an outsider's opinion about a
relationship the outsider does not understand.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def fridge_line() -> str:
    """The midnight fridge line, punchline last."""
    scene = "At midnight I opened the fridge and negotiated with the yogurt"
    turn = "like its expiry date was advice from someone who doesn't know us."
    return f"{scene} {turn}"


def check_line(line: str) -> str:
    """Enforce the gate: one sentence of 1 to 280 characters.

    Also rejects stray surrounding whitespace and extra lines, so the
    judged text is exactly the line and nothing else.
    """
    if line != line.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1..{MAX_CHARS} characters")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return line


def write_entry(path: str = OUTPUT_PATH) -> str:
    line = check_line(fridge_line())
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    return line


if __name__ == "__main__":
    print(write_entry())
