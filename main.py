# Last Cookie Excuse: one funny line, at most 120 characters.
# Angle: not greed but peacekeeping. The eater claims to have saved
# the cookie from a family fight, and the twist is the family's own
# Christmas-is-about-sharing sermon turned back on them.
# Gate: one line, 1-120 characters, written to entry.txt.
import os

LINE = 'I rescued the last cookie from being fought over by people who keep saying Christmas is about sharing.'


def validate(line):
    assert "\n" not in line, "must be one line"
    assert 1 <= len(line) <= 120, len(line)
    assert line.strip(), "must not be blank"


def main():
    validate(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
