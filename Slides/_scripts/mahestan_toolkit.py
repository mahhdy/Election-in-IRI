# -*- coding: utf-8 -*-
"""
جعبه‌ابزار نسل دومِ اسلایدهای اینستاگرامی — سبکِ رنگی و هنرمندانه (الهام از «طرح مهستان»)
پس‌زمینه‌ی تیره‌ی سبزآبی-بنفش با درخشش، آیکون‌های خطیِ نئونی، کارت‌های رنگی، فونت درشت و خوانا.
بوم: مربعِ ۱۰۸۰×۱۰۸۰ (مناسب اینستاگرام)، خروجی نهایی به PNG/WEBP نیز تبدیل می‌شود.
"""
import html, math

IW, IH = 1080, 1080

# ---------------------------------------------------------------- پالت رنگیِ زنده
TEAL = "#26c6da"
CYAN = "#4fd1e8"
PINK = "#ec407a"
PURPLE = "#7c4dff"
VIOLET = "#9575cd"
GREEN = "#26a69a"
LIME = "#66bb6a"
AMBER = "#ffb300"
GOLD = "#ffca28"
RED = "#ef5350"
BLUE = "#42a5f5"
WHITE = "#ffffff"
INK = "#0b1220"

PALETTE_CYCLE = [TEAL, PINK, AMBER, PURPLE, LIME, BLUE, RED, VIOLET]


def esc(s):
    return html.escape(str(s), quote=False)


_FA_DIGITS = str.maketrans("0123456789.", "۰۱۲۳۴۵۶۷۸۹٫")


def fa_num(x):
    return str(x).translate(_FA_DIGITS)


def text(x, y, s, size=16, color=WHITE, weight=400, anchor="middle", opacity=1):
    op = f' opacity="{opacity}"' if opacity != 1 else ""
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}"{op}>{esc(s)}</text>\n'


def multiline(x, y, lines, size=44, color=WHITE, weight=900, anchor="middle", line_height=None):
    lh = line_height or (size * 1.22)
    out = ""
    for i, ln in enumerate(lines):
        out += text(x, y + i * lh, ln, size=size, color=color, weight=weight, anchor=anchor)
    return out


def wrapped_text(x, y, s, size=24, color="rgba(255,255,255,0.92)", weight=400, anchor="middle",
                  max_chars=30, line_height=None):
    words = s.split(" ")
    lines, cur = [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if len(trial) > max_chars and cur:
            lines.append(cur)
            cur = wd
        else:
            cur = trial
    if cur:
        lines.append(cur)
    lh = line_height or (size * 1.5)
    out = ""
    for i, ln in enumerate(lines):
        out += text(x, y + i * lh, ln, size=size, color=color, weight=weight, anchor=anchor)
    return out, len(lines)


# ---------------------------------------------------------------- defs مشترک
def build_defs(glow_colors=(TEAL, PURPLE)):
    c1, c2 = glow_colors
    return f"""
<defs>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Vazirmatn:wght@100;300;400;500;700;800;900&amp;display=swap');
    * {{ font-family: 'Vazirmatn', sans-serif; }}
  </style>
  <linearGradient id="mbg" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" stop-color="#0d2b34"/>
    <stop offset="45%" stop-color="#0e1730"/>
    <stop offset="100%" stop-color="#1a1030"/>
  </linearGradient>
  <radialGradient id="glow1" cx="18%" cy="14%" r="55%">
    <stop offset="0%" stop-color="{c1}" stop-opacity="0.35"/>
    <stop offset="100%" stop-color="{c1}" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="glow2" cx="88%" cy="90%" r="50%">
    <stop offset="0%" stop-color="{c2}" stop-opacity="0.28"/>
    <stop offset="100%" stop-color="{c2}" stop-opacity="0"/>
  </radialGradient>
  <filter id="mglow" x="-60%" y="-60%" width="220%" height="220%">
    <feGaussianBlur stdDeviation="6" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <filter id="mglowsoft" x="-100%" y="-100%" width="300%" height="300%">
    <feGaussianBlur stdDeviation="60"/>
  </filter>
  <filter id="cardsh"><feDropShadow dx="0" dy="6" stdDeviation="14" flood-color="#000" flood-opacity="0.35"/></filter>
</defs>
"""


def svg_open():
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {IW} {IH}" dir="rtl">'


def base_bg(dot_grid=True):
    out = f'<rect width="{IW}" height="{IH}" fill="url(#mbg)"/>\n'
    out += f'<rect width="{IW}" height="{IH}" fill="url(#glow1)"/>\n'
    out += f'<rect width="{IW}" height="{IH}" fill="url(#glow2)"/>\n'
    if dot_grid:
        out += '<g opacity="0.12">\n'
        for gx in range(40, IW, 90):
            for gy in range(40, IH, 90):
                out += f'<circle cx="{gx}" cy="{gy}" r="1.4" fill="#ffffff"/>\n'
        out += '</g>\n'
    return out


def top_badge(series_label, n, total, x=None, y=54):
    """نشان بالای صفحه: «کتاب X • اسلاید N از M» — گوشه‌ی بالا-راست."""
    label = f"{series_label} • اسلاید {fa_num(n)} از {fa_num(total)}"
    w = 60 + len(label) * 11.5
    x = IW - 60 - w if x is None else x
    out = f'<rect x="{x}" y="{y}" width="{w}" height="52" rx="26" fill="rgba(255,255,255,0.06)" stroke="rgba(255,255,255,0.18)" stroke-width="1.3"/>\n'
    out += text(x + w / 2, y + 33, label, size=16.5, color="rgba(255,255,255,0.85)", weight=600)
    return out


def title_block(lines, y=210, size=52, color=WHITE, weight=900, line_height=None):
    return multiline(IW / 2, y, lines, size=size, color=color, weight=weight, line_height=line_height)


def icon_glow(cx, cy, r, color, path_fn):
    """دایره‌ی نئونیِ پشتِ آیکون + خودِ آیکون (path_fn یک تابع است که رشته‌ی <path>/<g> آیکون را برمی‌گرداند)."""
    out = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}" opacity="0.14" filter="url(#mglowsoft)"/>\n'
    out += f'<g filter="url(#mglow)" stroke="{color}" fill="none" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">\n'
    out += path_fn(cx, cy, r * 0.62)
    out += '</g>\n'
    return out


# -------------------------------------------------------------------- آیکون‌ها
def icon_ballot(cx, cy, s):
    """صندوق رأی با برگه"""
    return (f'<rect x="{cx-s}" y="{cy-s*0.15}" width="{2*s}" height="{s*1.35}" rx="8"/>'
            f'<path d="M {cx-s*0.35} {cy-s*0.15} L {cx} {cy-s*0.75} L {cx+s*0.35} {cy-s*0.15}"/>'
            f'<line x1="{cx-s*0.3}" y1="{cy+s*0.2}" x2="{cx+s*0.3}" y2="{cy+s*0.2}"/>')


def icon_scale(cx, cy, s):
    """ترازو (عدالت)"""
    return (f'<line x1="{cx}" y1="{cy-s}" x2="{cx}" y2="{cy+s*0.8}"/>'
            f'<line x1="{cx-s}" y1="{cy-s*0.55}" x2="{cx+s}" y2="{cy-s*0.55}"/>'
            f'<path d="M {cx-s} {cy-s*0.55} l -{s*0.35} {s*0.6} a {s*0.4} {s*0.3} 0 0 0 {s*0.7} 0 Z"/>'
            f'<path d="M {cx+s} {cy-s*0.55} l -{s*0.35} {s*0.6} a {s*0.4} {s*0.3} 0 0 0 {s*0.7} 0 Z"/>'
            f'<line x1="{cx-s*0.4}" y1="{cy+s*0.8}" x2="{cx+s*0.4}" y2="{cy+s*0.8}"/>')


def icon_check(cx, cy, s):
    return f'<path d="M {cx-s*0.7} {cy} l {s*0.4} {s*0.4} l {s*0.8} -{s*0.9}"/><circle cx="{cx}" cy="{cy}" r="{s}"/>'


def icon_x(cx, cy, s):
    return (f'<line x1="{cx-s*0.5}" y1="{cy-s*0.5}" x2="{cx+s*0.5}" y2="{cy+s*0.5}"/>'
            f'<line x1="{cx+s*0.5}" y1="{cy-s*0.5}" x2="{cx-s*0.5}" y2="{cy+s*0.5}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{s}"/>')


def icon_eye(cx, cy, s):
    return (f'<path d="M {cx-s} {cy} Q {cx} {cy-s*0.7} {cx+s} {cy} Q {cx} {cy+s*0.7} {cx-s} {cy} Z"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{s*0.28}"/>')


def icon_people(cx, cy, s):
    out = ""
    for dx in (-s * 0.55, s * 0.55):
        out += f'<circle cx="{cx+dx}" cy="{cy-s*0.35}" r="{s*0.28}"/>'
        out += f'<path d="M {cx+dx-s*0.35} {cy+s*0.55} Q {cx+dx} {cy} {cx+dx+s*0.35} {cy+s*0.55}"/>'
    return out


def icon_bank(cx, cy, s):
    return (f'<line x1="{cx-s}" y1="{cy+s*0.7}" x2="{cx+s}" y2="{cy+s*0.7}"/>'
            f'<path d="M {cx-s*0.9} {cy-s*0.1} L {cx} {cy-s*0.9} L {cx+s*0.9} {cy-s*0.1} Z"/>'
            f'<line x1="{cx-s*0.7}" y1="{cy-s*0.1}" x2="{cx-s*0.7}" y2="{cy+s*0.55}"/>'
            f'<line x1="{cx-s*0.25}" y1="{cy-s*0.1}" x2="{cx-s*0.25}" y2="{cy+s*0.55}"/>'
            f'<line x1="{cx+s*0.25}" y1="{cy-s*0.1}" x2="{cx+s*0.25}" y2="{cy+s*0.55}"/>'
            f'<line x1="{cx+s*0.7}" y1="{cy-s*0.1}" x2="{cx+s*0.7}" y2="{cy+s*0.55}"/>')


def icon_chain(cx, cy, s):
    out = ""
    for i, dx in enumerate((-s * 0.5, s * 0.5)):
        out += f'<ellipse cx="{cx+dx}" cy="{cy}" rx="{s*0.42}" ry="{s*0.62}" transform="rotate(30 {cx+dx} {cy})"/>'
    return out


def icon_signpost(cx, cy, s):
    return (f'<line x1="{cx}" y1="{cy-s}" x2="{cx}" y2="{cy+s}"/>'
            f'<path d="M {cx} {cy-s*0.5} h {s*0.8} l {s*0.25} {s*0.22} l -{s*0.25} {s*0.22} h -{s*0.8} Z"/>'
            f'<path d="M {cx} {cy-s*0.05} h -{s*0.8} l -{s*0.25} {s*0.22} l {s*0.25} {s*0.22} h {s*0.8} Z"/>')


def icon_shield(cx, cy, s):
    return f'<path d="M {cx} {cy-s} L {cx+s*0.8} {cy-s*0.55} V {cy+s*0.15} Q {cx+s*0.8} {cy+s*0.9} {cx} {cy+s*1.1} Q {cx-s*0.8} {cy+s*0.9} {cx-s*0.8} {cy+s*0.15} V {cy-s*0.55} Z"/>'


def icon_chart_pie(cx, cy, s):
    return (f'<circle cx="{cx}" cy="{cy}" r="{s}"/>'
            f'<path d="M {cx} {cy} L {cx} {cy-s} A {s} {s} 0 0 1 {cx+s*0.85} {cy+s*0.5} Z"/>'
            f'<line x1="{cx}" y1="{cy}" x2="{cx+s*0.85}" y2="{cy+s*0.5}"/>')


def icon_document(cx, cy, s):
    return (f'<path d="M {cx-s*0.7} {cy-s} h {s*0.9} l {s*0.5} {s*0.5} v {s*1.1} h -{s*1.4} Z"/>'
            f'<line x1="{cx-s*0.4}" y1="{cy-s*0.2}" x2="{cx+s*0.4}" y2="{cy-s*0.2}"/>'
            f'<line x1="{cx-s*0.4}" y1="{cy+s*0.15}" x2="{cx+s*0.4}" y2="{cy+s*0.15}"/>'
            f'<line x1="{cx-s*0.4}" y1="{cy+s*0.5}" x2="{cx+s*0.1}" y2="{cy+s*0.5}"/>')


def icon_calendar(cx, cy, s):
    return (f'<rect x="{cx-s}" y="{cy-s*0.7}" width="{2*s}" height="{s*1.6}" rx="8"/>'
            f'<line x1="{cx-s}" y1="{cy-s*0.2}" x2="{cx+s}" y2="{cy-s*0.2}"/>'
            f'<line x1="{cx-s*0.5}" y1="{cy-s*1.05}" x2="{cx-s*0.5}" y2="{cy-s*0.5}"/>'
            f'<line x1="{cx+s*0.5}" y1="{cy-s*1.05}" x2="{cx+s*0.5}" y2="{cy-s*0.5}"/>')


def icon_flag(cx, cy, s):
    return (f'<line x1="{cx-s*0.7}" y1="{cy-s}" x2="{cx-s*0.7}" y2="{cy+s}"/>'
            f'<path d="M {cx-s*0.7} {cy-s} h {s*1.4} l -{s*0.35} {s*0.45} l {s*0.35} {s*0.45} h -{s*1.4}"/>')


def icon_gavel(cx, cy, s):
    return (f'<line x1="{cx-s*0.6}" y1="{cy+s*0.6}" x2="{cx+s*0.9}" y2="{cy-s*0.9}"/>'
            f'<rect x="{cx-s*0.75}" y="{cy-s*0.15}" width="{s*0.75}" height="{s*0.4}" rx="4" transform="rotate(-45 {cx-s*0.4} {cy})"/>'
            f'<line x1="{cx-s}" y1="{cy+s}" x2="{cx+s*0.1}" y2="{cy+s}"/>')


def icon_book(cx, cy, s):
    return (f'<path d="M {cx} {cy-s*0.7} Q {cx-s} {cy-s} {cx-s} {cy-s*0.7} V {cy+s*0.8} Q {cx-s} {cy+s*0.5} {cx} {cy+s*0.8} Z"/>'
            f'<path d="M {cx} {cy-s*0.7} Q {cx+s} {cy-s} {cx+s} {cy-s*0.7} V {cy+s*0.8} Q {cx+s} {cy+s*0.5} {cx} {cy+s*0.8} Z"/>')


ICONS = {
    "ballot": icon_ballot, "scale": icon_scale, "check": icon_check, "x": icon_x,
    "eye": icon_eye, "people": icon_people, "bank": icon_bank, "chain": icon_chain,
    "signpost": icon_signpost, "shield": icon_shield, "pie": icon_chart_pie,
    "doc": icon_document, "calendar": icon_calendar, "flag": icon_flag,
    "gavel": icon_gavel, "book": icon_book,
}


def icon(name, cx, cy, r=70, color=TEAL):
    return icon_glow(cx, cy, r, color, ICONS[name])


# ---------------------------------------------------------------- کارت‌ها و چیدمان‌ها
def rcard(x, y, w, h, rx=22, fill="rgba(255,255,255,0.055)", stroke="rgba(255,255,255,0.14)", sw=1.4, shadow=True):
    sh = ' filter="url(#cardsh)"' if shadow else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{sh}/>\n'


def bottom_bar_card(x, y, w, h, color, rx=22):
    out = rcard(x, y, w, h, rx=rx)
    out += f'<rect x="{x+16}" y="{y+h-7}" width="{w-32}" height="5" rx="2.5" fill="{color}"/>\n'
    return out


def desc_card(cx_center, y, w, h, icon_name, color, title, desc, desc_size=25, title_size=27):
    x = cx_center - w / 2
    out = bottom_bar_card(x, y, w, h, color)
    out += icon(icon_name, cx_center, y + 92, r=62, color=color)
    out += text(cx_center, y + 178, title, size=title_size, color=WHITE, weight=800)
    dl, _ = wrapped_text(cx_center, y + 222, desc, size=desc_size, color="rgba(255,255,255,0.82)", max_chars=20, line_height=desc_size*1.5)
    out += dl
    return out


def number_badge(x, y, n, color, r=22):
    out = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>\n'
    out += text(x, y + r * 0.35, fa_num(n), size=r * 1.05, color=INK, weight=900)
    return out


def principle_card(x, y, w, h, n, color, title, desc, title_size=23, desc_size=17.5):
    out = rcard(x, y, w, h, rx=18)
    out += f'<rect x="{x}" y="{y}" width="6" height="{h}" rx="3" fill="{color}"/>\n'
    out += number_badge(x + w - 40, y + 40, n, color, r=22)
    tl, tn = wrapped_text(x + w/2 - 15, y + 46, title, size=title_size, color=WHITE, weight=800, max_chars=15, line_height=title_size*1.3)
    out += tl
    dy = y + 46 + tn * title_size * 1.3 + 20
    dl, _ = wrapped_text(x + w/2 - 15, dy, desc, size=desc_size, color="rgba(255,255,255,0.75)", max_chars=22, line_height=desc_size*1.45)
    out += dl
    return out


def contrast_pair(cx_center, y, w_each, h, gap, left, right):
    """جفتِ کارتِ متضاد (مانند آری/نه یا سنتی/جدید)، هرکدام (رنگ، آیکون یا None، عنوان، توضیح)."""
    lx = cx_center - gap/2 - w_each
    rx = cx_center + gap/2
    out = ""
    for x, (color, ic, title, desc) in ((lx, left), (rx, right)):
        out += bottom_bar_card(x, y, w_each, h, color)
        cxm = x + w_each/2
        yy = y + 55
        if ic:
            out += icon(ic, cxm, y + 85, r=55, color=color)
            yy = y + 165
        tl, tn = wrapped_text(cxm, yy, title, size=24, color=color, weight=800, max_chars=16, line_height=32)
        out += tl
        dl, _ = wrapped_text(cxm, yy + tn*32 + 26, desc, size=18, color="rgba(255,255,255,0.78)", max_chars=17, line_height=27)
        out += dl
    return out


def stat_chip(x, y, w, h, value, label, color):
    out = rcard(x, y, w, h, rx=18)
    out += text(x + w/2, y + h*0.48, value, size=40, color=color, weight=900)
    out += text(x + w/2, y + h*0.76, label, size=16, color="rgba(255,255,255,0.72)")
    return out


def callout(x, y, w, h, text_str, color=GOLD, size=24):
    out = rcard(x, y, w, h, rx=18, fill=f"{color}18", stroke=color, sw=1.6)
    dl, _ = wrapped_text(x + w/2, y + h/2 - 6, text_str, size=size, color=WHITE, weight=700, max_chars=32, line_height=size*1.5)
    out += dl
    return out


def progress_dots(cx, y, n, active_color=TEAL):
    """نقاطِ کوچکِ نشان‌دهنده‌ی موقعیتِ اسلاید در سری (اختیاری، زیرِ فوتر)."""
    return ""


def footer_page(n, total, series_color=TEAL):
    out = text(IW/2, IH - 34, f"{fa_num(n)} / {fa_num(total)}", size=17, color="rgba(255,255,255,0.4)", weight=700)
    return out


def numbered_list_card(x, y, w, h, items, color=TEAL, item_size=22, title_pad=16):
    """کارتِ فهرستِ شماره‌گذاری‌شده (برای زنجیره‌های مرحله‌ای مانند فرایند هفت‌حلقه‌ای)."""
    out = rcard(x, y, w, h, rx=20)
    n = len(items)
    row_h = (h - title_pad * 2) / n
    for i, it in enumerate(items):
        ry = y + title_pad + i * row_h + row_h / 2
        out += number_badge(x + w - 45, ry, i + 1, color, r=19)
        out += text(x + w - 80, ry + item_size * 0.35, it, size=item_size, color="rgba(255,255,255,0.9)", weight=600, anchor="end")
        if i < n - 1:
            out += f'<line x1="{x+28}" y1="{ry+row_h/2}" x2="{x+w-28}" y2="{ry+row_h/2}" stroke="rgba(255,255,255,0.07)"/>\n'
    return out


def spectrum_row(x, y, w, h, items):
    """ردیفِ افقیِ گزینه‌ها روی یک طیف (مثلاً از اعلی تا نمایشی)؛ items: (رنگ, عنوان, توضیحِ کوتاه)."""
    n = len(items)
    gap = 18
    cw = (w - gap * (n - 1)) / n
    out = ""
    for i, (color, title, desc) in enumerate(items):
        cx = x + i * (cw + gap)
        out += bottom_bar_card(cx, y, cw, h, color)
        out += text(cx + cw/2, y + 45, title, size=19, color=color, weight=800)
        dl, _ = wrapped_text(cx + cw/2, y + 85, desc, size=14.5, color="rgba(255,255,255,0.78)", max_chars=14, line_height=21)
        out += dl
    return out
