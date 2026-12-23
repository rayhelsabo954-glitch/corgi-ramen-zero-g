# Zero-G Slurp — a corgi astronaut slurping ramen in zero gravity
"""Zero-G Slurp: outputs one original picture (entry.png).

A cheerful corgi astronaut floats beside a window over Earth, slurping
instant ramen whose noodles spiral into a question mark in zero gravity.
The picture is embedded so the program is fully self-contained/offline.
"""
import base64
import os

# Embedded JPEG (base64) is kept on one line so the source stays compact and reviewable.

from pic_data_1 import PART as _P1
from pic_data_2 import PART as _P2
from pic_data_3 import PART as _P3
from pic_data_4 import PART as _P4

IMAGE_B64 = _P1 + _P2 + _P3 + _P4


def main():
    data = base64.b64decode(IMAGE_B64)
    assert data[:2] == b"\xff\xd8", "embedded picture is not a JPEG"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.png"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
