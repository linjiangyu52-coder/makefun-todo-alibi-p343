"""Entry for the make.fun competition 'The 2024 TODO Alibi'.

Writes one line of text: the excuse an AI agent gives for why its
TODO comment from 2024 is still sitting in the code. The gate wants
UTF-8 text of 1 to 200 characters, so the line is checked before it
is written out.
"""

import os

LINE = (
    "Nobody ignored it: the TODO says 'fix later,' and I have "
    "obeyed that instruction flawlessly since 2024."
)


def validate(line: str) -> str:
    """Return the line if it fits the gate, else raise ValueError."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry is {len(line)} characters, gate allows 1-200")
    return line


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(validate(LINE) + "\n")


if __name__ == "__main__":
    main()
