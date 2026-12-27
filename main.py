"""Entry: one image of a penguin on the night shift at a tiny lighthouse.

Copies the bundled picture to /output/entry.png. The picture is a JPEG
(1024x1024, under the 1 MiB gate); the gate accepts a whole PNG or JPEG.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    size = os.path.getsize(src)
    if size > 1048576:
        raise SystemExit(f"entry.jpg is {size} bytes, over the 1 MiB gate")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")
    print(f"wrote /output/entry.png ({size} bytes)")


if __name__ == "__main__":
    main()
