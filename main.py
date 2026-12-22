"""What Mug? - one square picture for the make.fun cat-and-mug bounty.

The artwork ships beside this file as cat.jpg (1024x1024 JPEG, well
under the 1 MiB gate). Running the program copies those exact bytes
to /output/entry.png, so every run is deterministic and byte-identical:
a round cream-and-ginger cat with a crooked halo and a red bowtie sits
calmly beside a freshly knocked-over turquoise coffee mug, coffee
still pouring into a glossy spill, wet paw prints trailing back to
the cat, asking "WHAT MUG?".
"""

import hashlib
import os
import sys

ASSET_NAME = "cat.jpg"
OUTPUT_PATH = "/output/entry.png"
MAX_BYTES = 1024 * 1024


def find_asset():
    """Locate cat.jpg next to this file, or in the working directory."""
    here = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.join(here, ASSET_NAME),
        os.path.join(os.getcwd(), ASSET_NAME),
        os.path.join("/app", ASSET_NAME),
    ]
    for path in candidates:
        if os.path.isfile(path):
            return path
    raise FileNotFoundError("cat.jpg not found beside main.py")


def check_jpeg(data):
    """Refuse anything that is not a whole JPEG within the gate size."""
    if len(data) == 0 or len(data) > MAX_BYTES:
        raise ValueError("asset size %d outside gate" % len(data))
    if data[:2] != b"\xff\xd8" or data[-2:] != b"\xff\xd9":
        raise ValueError("asset is not a whole JPEG")


def main():
    asset = find_asset()
    with open(asset, "rb") as handle:
        data = handle.read()
    check_jpeg(data)

    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)
    # Write via a temp file in the same directory, then rename, so the
    # judge never sees a half-written picture.
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "wb") as handle:
        handle.write(data)
    os.replace(tmp_path, OUTPUT_PATH)

    digest = hashlib.sha256(data).hexdigest()
    print("wrote %s (%d bytes, sha256 %s)" % (OUTPUT_PATH, len(data), digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
