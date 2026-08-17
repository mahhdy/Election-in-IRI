# -*- coding: utf-8 -*-
"""مونتاژ نهایی و نوشتن ۵۱ اسلاید اصلی به فایل‌های SVG."""
import sys, os, re
sys.path.insert(0, os.path.dirname(__file__))
from toolkit import *
import content_ch1 as c1
import content_ch2_3 as c23
import content_ch4 as c4
import content_ch5 as c5
import content_ch6 as c6
import content_ch7_8 as c78
import content_appendix as ap

OUT_DIR = os.path.join(os.path.dirname(__file__), "..")

SLIDE_FUNCS = [
    c1.s01, c1.s02, c1.s03, c1.s04, c1.s05, c1.s06, c1.s07, c1.s08,
    c23.s09, c23.s10, c23.s11, c23.s12, c23.s13, c23.s14, c23.s15, c23.s16, c23.s17,
    c4.s18, c4.s19, c4.s20, c4.s21, c4.s22,
    c5.s23, c5.s24, c5.s25, c5.s26, c5.s27, c5.s28, c5.s29,
    c6.s30, c6.s31, c6.s32, c6.s33, c6.s34, c6.s35, c6.s36, c6.s37,
    c78.s38, c78.s39, c78.s40, c78.s41, c78.s42, c78.s43, c78.s44, c78.s45, c78.s46, c78.s47,
    ap.s48, ap.s49, ap.s50, ap.s51,
]

TOTAL = len(SLIDE_FUNCS)
assert TOTAL == 51, f"expected 51 slides, got {TOTAL}"


def slugify(title):
    # حذف کاراکترهای غیرلاتین برای نام فایل خوانا؛ استفاده از یک برچسبِ کوتاهِ انگلیسیِ دستی در عوض
    return None


# برچسبِ فایلِ انگلیسیِ کوتاه برای هر اسلاید (خوانایی نام فایل در سیستم‌عامل)
SLUGS = [
    "cover", "roadmap", "definition", "voter-requirements", "institutional-chain",
    "bounded-rationality", "typology", "costa-rica-case",
    "democracy-theories", "four-functions", "electoral-authoritarianism", "party-functions",
    "why-new-model", "ftieqm-pyramid", "scoring-scale", "aggregation-formula", "score-mapping",
    "constitution-articles", "oversight-evolution", "institutional-flow", "dual-legitimacy", "guardian-council",
    "presidential-turnout", "presidential-detail", "parliament-turnout", "experts-councils", "referendums",
    "wave-pattern-summary", "methodology-warning",
    "mass-vs-civil", "parties-in-iran", "macro-factors", "case-1388", "disqualification-waves",
    "protest-voting", "deep-state", "velvet-revolution",
    "periodization-timeline", "periods-comparison", "nonlinear-quote",
    "ftieqm-scoring-table", "os-trajectory", "totalitarianism-test", "instrument-vs-contest",
    "tradition-modernity", "final-propositions", "future-scenarios",
    "international-indices", "turning-points", "agency-dichotomies", "closing-summary",
]
assert len(SLUGS) == 51


def render_slide(i, spec):
    if spec.get("custom"):
        body = bg() + spec["body"]
    else:
        body = bg()
        body += header(spec["title"], spec["subtitle"], i, TOTAL, spec["chapter"])
        body += spec["body"]
        body += footer(spec["source"])
    return svg_open(W, H) + COMMON_DEFS + body + svg_close()


def main():
    for i, (fn, slug) in enumerate(zip(SLIDE_FUNCS, SLUGS), start=1):
        spec = fn()
        svg = render_slide(i, spec)
        fname = f"slide-{i:02d}-{slug}.svg"
        path = os.path.join(OUT_DIR, fname)
        with open(path, "w", encoding="utf-8") as f:
            f.write(svg)
        print("wrote", fname)
    print(f"\nDone. {TOTAL} slides written to {os.path.abspath(OUT_DIR)}")


if __name__ == "__main__":
    main()
