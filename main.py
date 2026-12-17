"""World's Worst Alarm Clock: Wake the Cat — make.fun entry.

The picture is the entry.png beside this file: a frantic twin-bell
alarm clock character screaming through a megaphone and banging a
tiny drum on a stack of pillows, while a fat orange cat sleeps
blissfully on its back, sleep mask on, one paw resting on the
clock, dreaming of fish. No text anywhere in the image.

Run locally with:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
The grader runs it with /output as the output directory.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    shutil.copyfile(SOURCE, dest)
    data = dest.read_bytes()
    assert data, "copied image is empty"
    # Gate sanity: whole JPEG (FF D8 ... FF D9) or PNG signature,
    # at most 1 MiB.
    assert len(data) <= 1_048_576, "image over the 1 MiB gate"
    if data[:3] == b"\xff\xd8\xff":
        assert data[-2:] == b"\xff\xd9", "truncated JPEG"
    elif data[:8] == b"\x89PNG\r\n\x1a\n":
        pass
    else:
        raise ValueError("entry.png is not a JPEG or PNG")


if __name__ == "__main__":
    main()
