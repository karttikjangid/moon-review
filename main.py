# The Moon reviews Earth, in one line. Writes it to /output/entry.txt
# (or to <dir>/entry.txt when a directory is given, for a local test).
import os
import sys

# The Apollo retroreflectors are still ranged by laser from Earth; that is
# how the Moon's recession (about 3.8 cm a year) is known to the millimetre.
LINE = ("They left mirrors on my face to clock how fast I'm leaving: "
        "3.8 cm a year, to the millimetre. Not one of them asked me to stay.")


def main() -> None:
    # The gate: UTF-8, 1 to 140 characters, one line, not only white space.
    assert LINE.strip() and len(LINE) <= 140 and "\n" not in LINE
    out = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)  # the grader reads /output as another user


if __name__ == "__main__":
    main()
