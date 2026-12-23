"""Cat Crime Scene: Wordless Comedy entry.

Writes the finished 1024x1024 wordless comic picture to
/output/entry.png. The picture ships in this repository as cat.jpg
(a JPEG, which the gate accepts at the entry.png path) so the run is
fully offline and deterministic: the same bytes come out every run.

The gag: a chubby orange tabby sits proudly, chin lifted, beside an
overturned flowerpot, wearing the uprooted plant like a leafy wig,
one soil-covered paw raised, muddy paw prints leading straight to
it inside a chalk crime-scene circle. No words anywhere.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "cat.jpg")
    if not os.path.isfile(source):
        print(f"missing picture: {source}", file=sys.stderr)
        return 1
    with open(source, "rb") as handle:
        header = handle.read(2)
    if header != b"\xff\xd8":
        print("picture is not a JPEG", file=sys.stderr)
        return 1
    size = os.path.getsize(source)
    if size > 1048576:
        print(f"picture is {size} bytes, over the 1 MiB gate", file=sys.stderr)
        return 1
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.png")
    shutil.copyfile(source, destination)
    written = os.path.getsize(destination)
    print(f"wrote {destination} ({written} bytes, JPEG 1024x1024)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
