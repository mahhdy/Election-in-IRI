# -*- coding: utf-8 -*-
"""جعبه‌ابزار اسلایدهای اینستاگرامی (کارت مربعی تیره با قاب درخشان) — هماهنگ با نمونه‌ی عراق."""
import html

IW, IH = 1080, 1080
GOLD = "#d4af37"
RED = "#e74c3c"
GREEN = "#2ecc71"
ORANGE = "#ff9800"
BLUE = "#00b4d8"
WHITE = "#ffffff"
NAVY = "#0a0e27"


def esc(s):
    return html.escape(str(s), quote=False)


_FA_DIGITS = str.maketrans("0123456789.", "۰۱۲۳۴۵۶۷۸۹٫")


def fa_num(x):
    return str(x).translate(_FA_DIGITS)


def text(x, y, s, size=16, color=WHITE, weight=400, anchor="middle"):
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{esc(s)}</text>\n'


def multiline(x, y, lines, size=44, color=GOLD, weight=900, anchor="middle", line_height=None):
    lh = line_height or (size * 1.18)
    out = ""
    for i, ln in enumerate(lines):
        out += text(x, y + i * lh, ln, size=size, color=color, weight=weight, anchor=anchor)
    return out


INSTA_DEFS = """
<defs>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Vazirmatn:wght@100;300;400;500;700;900&amp;display=swap');
    * { font-family: 'Vazirmatn', sans-serif; }
  </style>
  <linearGradient id="ibg" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" style="stop-color:#0a0e27"/>
    <stop offset="55%" style="stop-color:#0d1333"/>
    <stop offset="100%" style="stop-color:#160b24"/>
  </linearGradient>
  <linearGradient id="goldTxt" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#f7dd9c"/>
    <stop offset="100%" stop-color="#c89a2e"/>
  </linearGradient>
  <filter id="ish"><feDropShadow dx="0" dy="3" stdDeviation="10" flood-color="#000" flood-opacity="0.5"/></filter>
  <filter id="glow"><feGaussianBlur stdDeviation="18" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
"""


def svg_open():
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {IW} {IH}" dir="rtl">'


def base_card(border_glow=NAVY):
    """پس‌زمینه‌ی کامل + قاب درخشان بیرونی + کارت گرد داخلی شیشه‌ای تیره."""
    out = f'<rect width="{IW}" height="{IH}" fill="url(#ibg)"/>\n'
    out += f'<rect x="4" y="4" width="{IW-8}" height="{IH-8}" rx="46" fill="none" stroke="{border_glow}" stroke-width="10" opacity="0.55" filter="url(#glow)"/>\n'
    out += f'<rect x="62" y="78" width="{IW-124}" height="{IH-156}" rx="34" fill="rgba(255,255,255,0.035)" stroke="rgba(255,255,255,0.09)" stroke-width="1.5" filter="url(#ish)"/>\n'
    return out


def tag(label, color=RED, x=115, y=118):
    w = 46 + len(label) * 15.5
    out = f'<rect x="{x}" y="{y}" width="{w}" height="46" rx="23" fill="{color}"/>\n'
    out += text(x + w / 2, y + 30, label, size=17, color=WHITE, weight=700)
    return out


def headline(lines, y=340, size=58, color="url(#goldTxt)"):
    return multiline(IW / 2, y, lines, size=size, color=color, weight=900)


def subhead(lines, y=440, size=26, color=WHITE, weight=400):
    return multiline(IW / 2, y, lines, size=size, color=color, weight=weight, line_height=size * 1.35)


def gold_rule(y=520, w=340):
    x1 = (IW - w) / 2
    return f'<line x1="{x1}" y1="{y}" x2="{x1+w}" y2="{y}" stroke="{GOLD}" stroke-width="3" opacity="0.75"/>\n'


def bottom_line(lines, y=880, size=23, highlight=None):
    """جمله‌ی پایانیِ برداشت کلیدی، با امکان هایلایتِ رنگی برای یک یا چند تکه‌متن با {H}...{/H}."""
    import re
    out = ""
    lh = size * 1.45
    for i, ln in enumerate(lines):
        yy = y + i * lh
        if "{H}" in ln:
            parts = re.split(r"(\{H\}.*?\{/H\})", ln)
            out += f'<text x="{IW/2}" y="{yy}" text-anchor="middle" font-size="{size}">'
            for p in parts:
                if p.startswith("{H}") and p.endswith("{/H}"):
                    out += f'<tspan fill="{GOLD}" font-weight="700">{esc(p[3:-4])}</tspan>'
                elif p:
                    out += f'<tspan fill="rgba(255,255,255,0.85)">{esc(p)}</tspan>'
            out += '</text>\n'
        else:
            out += text(IW / 2, yy, ln, size=size, color="rgba(255,255,255,0.85)")
    return out


def page_no(n, total=12):
    return text(IW - 95, IH - 78, f"{fa_num(n)} / {fa_num(total)}", size=22, color="rgba(255,255,255,0.32)", weight=700, anchor="end")


def stat_box(x, y, w, h, value, label, color=GOLD, value_size=40, label_size=15):
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="rgba(255,255,255,0.035)" stroke="rgba(255,255,255,0.09)" stroke-width="1.3"/>\n'
    out += text(x + w/2, y + h*0.46, value, size=value_size, color=color, weight=900)
    out += text(x + w/2, y + h*0.74, label, size=label_size, color="rgba(255,255,255,0.65)")
    return out


def bars_row(x, y, w, h, cats, vals, max_v, colors):
    n = len(cats)
    gap = w / n
    bw = gap * 0.42
    out = ""
    for i, (c, v) in enumerate(zip(cats, vals)):
        bh = (v / max_v) * h
        bx = x + i * gap + (gap - bw) / 2
        by = y + h - bh
        out += f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="6" fill="{colors[i]}"/>\n'
        out += text(bx + bw/2, by - 12, fa_num(v), size=22, color=colors[i], weight=900)
        out += text(bx + bw/2, y + h + 30, c, size=15, color="rgba(255,255,255,0.6)")
    return out
