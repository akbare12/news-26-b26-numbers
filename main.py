"""Entry program for news-image-20261126 (layout V24, account b26).

Copies the pre-rendered entry.png (drawn at build time by gen.py with
PIL) into the grader's output directory. Standard library only: no PIL,
no numpy, no network, no environment secrets. The image itself is the
entry; this program only moves its bytes, byte for byte, so both grader
runs write identical output.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # The grader runs this program twice and requires identical bytes,
    # so confirm the copy landed whole before returning.
    assert os.path.getsize(dst) == os.path.getsize(src), "short copy"


if __name__ == "__main__":
    main()
