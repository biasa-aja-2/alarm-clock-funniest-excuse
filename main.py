"""Write the alarm clock's funniest excuse to entry.txt.

Pure stdlib, deterministic: the same single line every run.
"""

import os

ENTRY = "Sorry, I overslept too. Even alarms need an alarm, and mine called in sick this morning."


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
