"""Forgive Me Before the Mirror Fogs.

A one-line note for a bathroom mirror: a small confession about the
last of the hot water, paid for with toast and jam, asking to be
forgiven before the glass steams over.
"""

import os

NOTE = (
    "Morning. I stole the last hot water, so I made toast, jam, "
    "and this confession. Forgive me before the mirror fogs?"
)


def main() -> None:
    # The note must stay a single glanceable line within the 140-char gate.
    assert "\n" not in NOTE and 1 <= len(NOTE) <= 140, len(NOTE)
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(NOTE)
    print(NOTE)


if __name__ == "__main__":
    main()
