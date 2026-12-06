#!/usr/bin/env python3
"""Entrypoint for news-image-20261206.

Regenerates entry.png byte-identically by running draw_frontpage.py.
Deterministic: no timestamps, no randomness, no network.
"""
import os
import runpy
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    sys.argv = [os.path.join(HERE, "draw_frontpage.py")]
    runpy.run_path(os.path.join(HERE, "draw_frontpage.py"),
                   run_name="__main__")


if __name__ == "__main__":
    main()
