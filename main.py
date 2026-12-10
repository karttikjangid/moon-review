# The Moon reviews Earth, in one line. Writes it to /output/entry.txt.
import os

LINE = ("They left mirrors on my face to clock how fast I'm leaving: "
        "3.8 cm a year, to the millimetre. Not one of them asked me to stay.")

assert 1 <= len(LINE) <= 140 and "\n" not in LINE
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
