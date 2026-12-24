"""Copy the finished cartoon out to the grader's output folder.

The picture itself is the entry: a golden retriever sitting bolt
upright on a teal sofa, stuffing on its head and in its mouth,
pretending the exploded cushion beside it is none of its doing.
This program simply hands that image to /output/entry.png.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    # The gate wants a whole 1024x1024 image of at most 1 MiB;
    # fail loudly here rather than ship a file that cannot pass.
    size = os.path.getsize(source)
    if size > 1024 * 1024:
        raise SystemExit(f"entry.jpg is {size} bytes, over the 1 MiB cap")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
