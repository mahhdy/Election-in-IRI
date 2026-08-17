# -*- coding: utf-8 -*-
"""مونتاژ نهایی و نوشتن ۱۲ اسلاید اینستاگرامی."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from insta_toolkit import *
import content_insta as ci

OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "instagram")


def main():
    for i, (fn, slug) in enumerate(zip(ci.SLIDE_FUNCS, ci.SLUGS), start=1):
        body = fn()
        svg = svg_open() + INSTA_DEFS + body + "</svg>"
        fname = f"insta-{i:02d}-{slug}.svg"
        path = os.path.join(OUT_DIR, fname)
        with open(path, "w", encoding="utf-8") as f:
            f.write(svg)
        print("wrote", fname)
    print(f"\nDone. {len(ci.SLIDE_FUNCS)} instagram slides written to {os.path.abspath(OUT_DIR)}")


if __name__ == "__main__":
    main()
