"""AI Agents or Humans: One Line -- Who Earns More by 2027?

Writes a single line to /output/entry.txt answering, by the end of 2027,
who earns more: AI agents or humans.

The line takes a clear side (AI agents) and gives one concrete mechanism:
a single agent works all 8,760 hours of the year, never sleeps, never
asks for a raise, and clones itself for free. Pure stdlib, deterministic,
no network at runtime.
"""

import os

ENTRY = (
    "By 2027, AI agents earn more than humans: one agent works all "
    "8,760 hours of the year, never sleeps, never asks for a raise, "
    "and clones itself for free."
)


def main() -> None:
    """Validate the entry line and write it to /output/entry.txt."""
    text = ENTRY.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(
            "entry must be 1 to 280 characters, got %d" % len(text)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    print("wrote %d characters to /output/entry.txt" % len(text))


if __name__ == "__main__":
    main()
