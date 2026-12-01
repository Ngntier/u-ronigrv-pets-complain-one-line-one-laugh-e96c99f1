"""One line, in a cat's voice, complaining about its human.

The cat's grievance: the human stares at a glowing laptop all day and
calls it work, but the moment the cat sits on the warm part, the cat is
the unprofessional one.
"""

import os

LINE = (
    "My human stares at a glowing box all day and calls it work, "
    "but the moment I sit on the warm part, I'm 'unprofessional.'"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
