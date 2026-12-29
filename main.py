"""Copy the prepared cat image to /output/entry.png for the judge.

The image is a 1024x1024 JPEG: an innocent golden kitten beside a torn
sofa armrest, stuffing still stuck to its paw.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "image.jpg")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        output_dir = os.path.join(here, "output")
        os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.png")
    with open(source, "rb") as src, open(destination, "wb") as dst:
        shutil.copyfileobj(src, dst)
    os.chmod(destination, 0o644)


if __name__ == "__main__":
    main()
