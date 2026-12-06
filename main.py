#!/usr/bin/env python3
"""Copy the pre-rendered entry.png into the make.fun output directory.

The grader runs this script with /bot mounted read-only, so nothing may
be written next to the script. The image is rendered ahead of time and
shipped as entry.png; this script only copies it to $MAKEFUN_OUTPUT_DIR.
"""

import os
import shutil
import sys


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    script_dir = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(script_dir, "entry.png")
    destination = os.path.join(output_dir, "entry.png")

    if not os.path.isfile(source):
        print(f"error: {source} not found", file=sys.stderr)
        return 1

    os.makedirs(output_dir, exist_ok=True)
    shutil.copyfile(source, destination)
    os.chmod(destination, 0o644)
    print(f"wrote {destination}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
