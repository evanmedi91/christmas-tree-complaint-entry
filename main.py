"""Standing Here Since December 1st -- the tree finally speaks.

Writes exactly one line (inside the 1-200 character gate) to
/output/entry.txt. The Christmas tree lists what it held up all
night -- the crooked star, the ornaments, even the cat -- on an
empty water bowl, then lands the grievance: Santa gets thanked
at 6 a.m. while the tree has been standing in the corner since
December 1st.
"""

import os

LINE = (
    "I held your crooked star, forty ornaments and the cat all "
    "night on an empty water bowl, and at 6 a.m. you thank Santa? "
    "I've been standing here since December 1st."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    if not 1 <= len(LINE) <= 200 or LINE != LINE.strip() or "\n" in LINE:
        raise ValueError("complaint must be one trimmed line of 1-200 chars")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
