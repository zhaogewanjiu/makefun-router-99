"""The router at 99 percent: 4.7GB, two walls, a microwave, then v9.

One line, self-checked against the bounty cap before writing.
"""

import os

LINE = "I carried 4.7GB through two walls and a microwave; at 99% I saw the filename 'final_FINAL_v9' and lost the will to finish what you clearly couldn't."
CAP = 180


def write_entry():
    assert len(LINE) == 148, len(LINE)
    assert len(LINE) <= CAP, (len(LINE), CAP)
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    write_entry()
