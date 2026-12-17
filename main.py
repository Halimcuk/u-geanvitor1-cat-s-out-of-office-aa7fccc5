"""Cat's Out-of-Office: one auto-reply line, written by the cat.

Tom is away, so the cat covers the inbox the only way it knows how:
asleep on top of it, with one non-negotiable 5:14 a.m. appointment.
"""

import os

LINE = (
    "Out of office: Tom is in Denver until Sunday, so I, his cat, am asleep "
    "on the inbox; my only meeting is 5:14 a.m., screaming 'mrrrow' at the "
    "hallway wall for reasons above your clearance."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
