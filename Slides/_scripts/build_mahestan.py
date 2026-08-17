# -*- coding: utf-8 -*-
"""مونتاژ و نوشتنِ چهار سریِ اسلایدِ اینستاگرامیِ سبکِ مهستانی (SVG)."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(__file__))
from mahestan_toolkit import *
import content_mahestan_a as ma
import content_mahestan_b as mb
import content_mahestan_c as mc
import content_mahestan_d as md

OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "instagram")

SERIES_LIST = [
    ("a", ma.SLIDE_FUNCS, ma.SLUGS),
    ("b", mb.SLIDE_FUNCS, mb.SLUGS),
    ("c", mc.SLIDE_FUNCS, mc.SLUGS),
    ("d", md.SLIDE_FUNCS, md.SLUGS),
]


def main():
    for old in glob.glob(os.path.join(OUT_DIR, "series-*.svg")):
        os.remove(old)
    for series_id, funcs, slugs in SERIES_LIST:
        for i, (fn, slug) in enumerate(zip(funcs, slugs), start=1):
            body = fn()
            svg = svg_open() + build_defs() + body + "</svg>"
            fname = f"series-{series_id}-{i:02d}-{slug}.svg"
            path = os.path.join(OUT_DIR, fname)
            with open(path, "w", encoding="utf-8") as f:
                f.write(svg)
            print("wrote", fname)
    print("Done.")


if __name__ == "__main__":
    main()
