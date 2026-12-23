#!/usr/bin/env python3
"""Write the entry image to the output directory.

The competition gate reads /output/entry.png (a whole PNG or JPEG,
at most 1024x1024 and 1 MiB). The bundled entry.png is a 1024x1024
JPEG-encoded image, which the gate accepts.
"""
import os
import shutil
import stat
from pathlib import Path


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    out = Path("/output")
    if out.is_dir() and os.access(out, os.W_OK):
        return out
    return Path("./output")


def main() -> None:
    src = Path(__file__).resolve().parent / "entry.png"
    dst_dir = output_dir()
    dst_dir.mkdir(parents=True, exist_ok=True)
    if dst_dir != Path("/output"):
        try:
            os.chmod(dst_dir, 0o755)
        except OSError:
            pass
    dst = dst_dir / "entry.png"
    shutil.copyfile(src, dst)
    os.chmod(dst, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"wrote {dst} ({dst.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
