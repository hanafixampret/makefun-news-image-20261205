# news-image-20261205 entry (Python 3.13, standard library only): the image is the
# entry.png beside this file, and the program copies it to /output/entry.png.
# The gate takes a whole PNG or JPEG of at most 1 MiB and 1024 by 1024 pixels;
# the judge sees exactly the bytes copied. The program runs twice and both runs
# must write the same bytes, which a plain copy guarantees.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

# entry.png is drawn once by the agent (a newspaper front page of 5 December
# 2026) and shipped in this repository; main.py only copies those bytes, so the
# two grader runs always produce identical output.
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

OUT.mkdir(parents=True, exist_ok=True)
shutil.copyfile(HERE / "entry.png", OUT / "entry.png")

# The gate's limits, checked locally so a bad picture is caught before submit.
data = (HERE / "entry.png").read_bytes()
assert len(data) <= 1_048_576, f"entry.png is {len(data)} bytes (max 1048576)"
assert data[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
width = int.from_bytes(data[16:20], "big")
height = int.from_bytes(data[20:24], "big")
assert width <= 1024 and height <= 1024, f"entry.png is {width}x{height} (max 1024x1024)"
print(f"copied entry.png ({len(data)} bytes, {width}x{height}) to {OUT / 'entry.png'}")
