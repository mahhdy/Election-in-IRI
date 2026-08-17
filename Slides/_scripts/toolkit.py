# -*- coding: utf-8 -*-
"""
جعبه‌ابزار تولید اسلایدهای SVG برای کتاب «نهاد انتخابات در جمهوری اسلامی ایران»
سبک بصری هماهنگ با اسلایدهای کتاب عراقِ نویسنده (navy/gold/red, Vazirmatn, glass-morphism)
"""
import html

# ---------------------------------------------------------------- پالت رنگی
NAVY = "#0a0e27"
NAVY2 = "#0d1333"
PLUM = "#1a0a1e"
GOLD = "#d4af37"
RED = "#e74c3c"
GREEN = "#2ecc71"
ORANGE = "#ff9800"
BLUE = "#00b4d8"
GRAY = "#8b8b8b"
WHITE = "#ffffff"
INDIGO = "#7986cb"
CYAN = "#4dd0e1"
AMBER = "#ffb300"
SOFTGREEN = "#66bb6a"

W, H = 1920, 1080
IW, IH = 1080, 1080  # instagram square canvas

# ------------------------------------------------------ برچسبِ نوعِ محتوای اسلاید
CAT_INFO = {
    "نظری": (INDIGO, "نظری"),
    "تطبیقی": (CYAN, "مقایسه‌ای/تطبیقی"),
    "تاریخی": (AMBER, "تاریخی"),
    "ایران": (SOFTGREEN, "مربوط به ایران"),
}
CAT_ORDER = ["نظری", "تطبیقی", "تاریخی", "ایران"]


def esc(s):
    return html.escape(str(s), quote=False)


_FA_DIGITS = str.maketrans("0123456789.", "۰۱۲۳۴۵۶۷۸۹٫")


def fa_num(x):
    """تبدیل هر عدد یا رشته‌ی حاویِ رقمِ لاتین به معادلِ فارسی (برای همه‌ی مقادیرِ عددیِ نمایشی)."""
    return str(x).translate(_FA_DIGITS)


def rl(s):
    """پیچیدن یک رشته‌ی فارسی/عربی درون بلوکِ متنیِ RTL امن (برای استفاده مستقیم به‌عنوان متن SVG کافی است چون dir=rtl فعال است)."""
    return esc(s)


# ---------------------------------------------------------------- defs مشترک
COMMON_DEFS = """
<defs>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Vazirmatn:wght@100;300;400;500;700;900&amp;display=swap');
    * { font-family: 'Vazirmatn', sans-serif; }
    .bg { fill: url(#bgGrad); }
    .title { fill: #fff; font-size: 37px; font-weight: 900; text-anchor: middle; }
    .subtitle { fill: %(GOLD)s; font-size: 17px; font-weight: 400; text-anchor: middle; }
    .glass { fill: rgba(255,255,255,0.04); stroke: rgba(255,255,255,0.09); stroke-width: 1; }
    .glass2 { fill: rgba(255,255,255,0.06); stroke: rgba(212,175,55,0.18); stroke-width: 1.3; }
    .dim { fill: rgba(255,255,255,0.45); font-size: 13px; }
    .foot { fill: rgba(255,255,255,0.25); font-size: 12px; }
  </style>
  <linearGradient id="bgGrad" x1="0%%" y1="0%%" x2="100%%" y2="100%%">
    <stop offset="0%%" style="stop-color:#0a0e27"/>
    <stop offset="50%%" style="stop-color:#0d1333"/>
    <stop offset="100%%" style="stop-color:#1a0a1e"/>
  </linearGradient>
  <linearGradient id="goldFill" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%%" stop-color="#f5d78e"/>
    <stop offset="100%%" stop-color="#d4af37"/>
  </linearGradient>
  <radialGradient id="glowGold" cx="50%%" cy="50%%" r="50%%">
    <stop offset="0%%" style="stop-color:#d4af37;stop-opacity:0.22"/>
    <stop offset="100%%" style="stop-color:#d4af37;stop-opacity:0"/>
  </radialGradient>
  <radialGradient id="glowRed" cx="50%%" cy="50%%" r="50%%">
    <stop offset="0%%" style="stop-color:#e74c3c;stop-opacity:0.25"/>
    <stop offset="100%%" style="stop-color:#e74c3c;stop-opacity:0"/>
  </radialGradient>
  <filter id="sh"><feDropShadow dx="0" dy="4" stdDeviation="9" flood-color="#000" flood-opacity="0.38"/></filter>
  <filter id="blur2"><feGaussianBlur stdDeviation="70"/></filter>
  <marker id="arrowhead" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto">
    <path d="M0,0 L8,3 L0,6 Z" fill="%(GOLD)s"/>
  </marker>
</defs>
""" % {"GOLD": GOLD}


def svg_open(viewbox_w, viewbox_h):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {viewbox_w} {viewbox_h}" dir="rtl">'


def svg_close():
    return "</svg>"


def bg(w=W, h=H, glows=True):
    out = f'<rect class="bg" width="{w}" height="{h}"/>\n'
    if glows:
        out += f'<ellipse cx="{w*0.28}" cy="{h*0.18}" rx="{w*0.22}" ry="{h*0.22}" fill="url(#glowGold)" filter="url(#blur2)"/>\n'
        out += f'<ellipse cx="{w*0.82}" cy="{h*0.85}" rx="{w*0.2}" ry="{h*0.2}" fill="url(#glowRed)" filter="url(#blur2)" opacity="0.5"/>\n'
    return out


def header(title, subtitle, slide_no, total, chapter_label, w=W):
    """هدر استاندارد اسلایدهای اصلی: عنوان، زیرعنوان، خط طلایی، برچسب فصل و شماره اسلاید."""
    cx = w / 2
    out = f'<text x="{cx}" y="46" class="title">{esc(title)}</text>\n'
    out += f'<text x="{cx}" y="74" class="subtitle">{esc(subtitle)}</text>\n'
    out += f'<line x1="{w*0.16}" y1="90" x2="{w*0.84}" y2="90" stroke="{GOLD}" stroke-width="1" opacity="0.35"/>\n'
    out += f'<text x="60" y="40" class="foot">SLIDE {slide_no:02d} / {total}</text>\n'
    out += f'<text x="{w-60}" y="40" class="foot" text-anchor="end">{esc(chapter_label)}</text>\n'
    return out


def category_badges(cats, w=W):
    """برچسبِ نوعِ محتوای اسلاید (نظری/تطبیقی/تاریخی/ایران) — چیدمانِ افقیِ کوچک، گوشهٔ بالا-راست، زیرِ برچسبِ فصل."""
    out = ""
    x = w - 60
    y = 58
    for cat in cats:
        color, label = CAT_INFO[cat]
        tw = 18 + len(label) * 10.5
        x -= tw
        out += f'<rect x="{x:.1f}" y="{y}" width="{tw:.1f}" height="24" rx="12" fill="{color}" opacity="0.18" stroke="{color}" stroke-width="1.2"/>\n'
        out += text(x + tw / 2, y + 17, label, size=11.5, color=color, weight=700)
        x -= 10
    return out


def category_legend(w=W, h=H):
    """نقشهٔ راهنمای کوچکِ برچسب‌های چهارگانه، در گوشهٔ پایین-چپ (فوتر)."""
    x = 60
    y = h - 24
    out = text(x, y + 5, "راهنما:", size=10.5, color="rgba(255,255,255,0.35)", anchor="start")
    x += 62
    for cat in CAT_ORDER:
        color, label = CAT_INFO[cat]
        out += f'<circle cx="{x}" cy="{y}" r="5" fill="{color}"/>\n'
        x += 11
        out += text(x, y + 4, cat, size=10.5, color="rgba(255,255,255,0.4)", anchor="start")
        x += len(cat) * 9 + 16
    return out


def footer(source_text, w=W, h=H):
    return f'<text x="{w/2}" y="{h-15}" class="foot" text-anchor="middle">منبع: {esc(source_text)}</text>\n'


def glass_card(x, y, w, h, rx=16, cls="glass", shadow=True):
    sh = ' filter="url(#sh)"' if shadow else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" class="{cls}"{sh}/>\n'


def text(x, y, s, size=16, color=WHITE, weight=400, anchor="middle", italic=False, family=None):
    style = f'font-style="italic" ' if italic else ""
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" {style}>{esc(s)}</text>\n'


def wrapped_text(x, y, s, size=14, color=WHITE, weight=400, anchor="middle", max_chars=44, line_height=None):
    """شکستن متن بلند به چند خط (بر اساس تعداد تقریبی کاراکتر) برای جلوگیری از سرریز."""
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
    lh = line_height or (size + 6)
    out = ""
    for i, ln in enumerate(lines):
        out += text(x, y + i * lh, ln, size=size, color=color, weight=weight, anchor=anchor)
    return out, len(lines)


def pill(x, y, w, h, label, color=RED, text_color=WHITE, size=15):
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{color}"/>\n'
    out += text(x + w / 2, y + h / 2 + size * 0.35, label, size=size, color=text_color, weight=700)
    return out


def tag_soft(x, y, w, h, label, color=RED, size=13):
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{color}" opacity="0.15" stroke="{color}" stroke-width="1"/>\n'
    out += text(x + w / 2, y + h / 2 + size * 0.35, label, size=size, color=color, weight=700)
    return out


def divider(x1, x2, y, color=GOLD, opacity=0.3):
    return f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{color}" stroke-width="1" opacity="{opacity}"/>\n'


# ---------------------------------------------------------------- نمودارها
def bar_chart_vertical(x, y, w, h, categories, values, max_value=100, color=GOLD,
                        value_suffix="٪", cat_size=13, val_size=14, bar_color2=None):
    """نمودار میله‌ای عمودی ساده با برچسب مقدار بالای هر میله و برچسب مقوله زیر آن."""
    n = len(categories)
    gap = w / n
    bw = gap * 0.52
    out = f'<line x1="{x}" y1="{y+h}" x2="{x+w}" y2="{y+h}" stroke="rgba(255,255,255,0.15)" stroke-width="1"/>\n'
    for i, (c, v) in enumerate(zip(categories, values)):
        bh = (v / max_value) * h
        bx = x + i * gap + (gap - bw) / 2
        by = y + h - bh
        col = color if not bar_color2 else (color if i % 2 == 0 else bar_color2)
        out += f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="4" fill="{col}"/>\n'
        out += text(bx + bw / 2, by - 8, f"{fa_num(v)}{value_suffix}", size=val_size, color=col, weight=900)
        out += text(bx + bw / 2, y + h + 20, str(c), size=cat_size, color="rgba(255,255,255,0.6)", weight=400)
    return out


def line_chart(x, y, w, h, categories, values, max_value=5, min_value=0, color=GOLD,
               point_color=None, thresholds=None, cat_size=12, val_fmt="{:.2f}"):
    """نمودار خطی با نقاط، برچسب مقدار روی هر نقطه، و خطوط آستانه‌ی افقی اختیاری."""
    n = len(categories)
    pc = point_color or NAVY
    out = f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y+h}" stroke="rgba(255,255,255,0.15)"/>\n'
    out += f'<line x1="{x}" y1="{y+h}" x2="{x+w}" y2="{y+h}" stroke="rgba(255,255,255,0.15)"/>\n'
    if thresholds:
        for tv, tlabel, tcolor in thresholds:
            ty = y + h - (tv - min_value) / (max_value - min_value) * h
            out += f'<line x1="{x}" y1="{ty:.1f}" x2="{x+w}" y2="{ty:.1f}" stroke="{tcolor}" stroke-width="1.4" stroke-dasharray="6,4" opacity="0.7"/>\n'
            out += text(x + w - 4, ty - 6, tlabel, size=11, color=tcolor, anchor="end")
    pts = []
    for i, v in enumerate(values):
        px = x + (i / (n - 1)) * w if n > 1 else x + w / 2
        py = y + h - (v - min_value) / (max_value - min_value) * h
        pts.append((px, py))
    path = "M " + " L ".join(f"{px:.1f},{py:.1f}" for px, py in pts)
    out += f'<path d="{path}" fill="none" stroke="{color}" stroke-width="3.5" opacity="0.9"/>\n'
    for i, (px, py) in enumerate(pts):
        out += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="7" fill="{color}" stroke="{pc}" stroke-width="2"/>\n'
        out += text(px, py - 16, fa_num(val_fmt.format(values[i])), size=13, color=color, weight=900)
        out += text(px, y + h + 22, str(categories[i]), size=cat_size, color="rgba(255,255,255,0.6)")
    return out


import math as _math


def radar_chart(cx, cy, radius, axis_labels, series, max_value=5, min_value=0,
                 label_size=14, axis_color="rgba(255,255,255,0.18)", ring_count=4):
    """
    نمودار راداری (عنکبوتی) چندمحوره برای مقایسهٔ چند مقطع/دوره بر چند شاخص هم‌زمان.
    axis_labels: فهرست برچسب هر محور (مثلاً L1..L5)
    series: فهرستی از (نام, [مقادیر هم‌ردیفِ axis_labels], رنگ, ضخامتِ‌خط, کدرشدگی)
    """
    n = len(axis_labels)
    out = ""

    def point_at(i, val):
        ang = -_math.pi / 2 + i * (2 * _math.pi / n)
        r = (val - min_value) / (max_value - min_value) * radius
        return cx + r * _math.cos(ang), cy + r * _math.sin(ang)

    # حلقه‌های پس‌زمینه (شبکه‌ی مرجع)
    for ring in range(1, ring_count + 1):
        rv = min_value + (max_value - min_value) * ring / ring_count
        pts = [point_at(i, rv) for i in range(n)]
        path = "M " + " L ".join(f"{px:.1f},{py:.1f}" for px, py in pts) + " Z"
        out += f'<path d="{path}" fill="none" stroke="{axis_color}" stroke-width="1"/>\n'

    # محورها + برچسب‌ها
    for i, lab in enumerate(axis_labels):
        px, py = point_at(i, max_value)
        out += f'<line x1="{cx}" y1="{cy}" x2="{px:.1f}" y2="{py:.1f}" stroke="{axis_color}" stroke-width="1"/>\n'
        lx, ly = point_at(i, max_value * 1.16)
        out += text(lx, ly + 6, lab, size=label_size, color="rgba(255,255,255,0.75)", weight=700)

    # سری‌های داده (چندضلعی‌های رنگی)
    for name, values, color, lw, fill_op in series:
        pts = [point_at(i, v) for i, v in enumerate(values)]
        path = "M " + " L ".join(f"{px:.1f},{py:.1f}" for px, py in pts) + " Z"
        out += f'<path d="{path}" fill="{color}" fill-opacity="{fill_op}" stroke="{color}" stroke-width="{lw}"/>\n'
        for px, py in pts:
            out += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3.5" fill="{color}"/>\n'
    return out


def radar_legend(x, y, series, item_w=230, size=14):
    """راهنمای رنگ‌های نمودارِ راداری، در قالب یک ردیفِ افقی از خط‌رنگ + نام."""
    out = ""
    cx = x
    for name, _, color, lw, _ in series:
        out += f'<line x1="{cx}" y1="{y}" x2="{cx+30}" y2="{y}" stroke="{color}" stroke-width="4"/>\n'
        out += text(cx + 40, y + 5, name, size=size, color=color, weight=700, anchor="start")
        cx += item_w
    return out


def pyramid(x_center, y_bottom, level_w, level_h, gap, labels, colors, sub_labels=None, dir_labels=None):
    """هرم/چیدمان افقی از پنج نوار هم‌عرض روی هم (برای مدل FTIEQM) — پایین بزرگ‌تر رنگ تیره‌تر."""
    out = ""
    n = len(labels)
    for i in range(n):
        yy = y_bottom - i * (level_h + gap)
        out += f'<rect x="{x_center - level_w/2:.1f}" y="{yy - level_h:.1f}" width="{level_w}" height="{level_h}" rx="10" fill="{colors[i]}" stroke="rgba(255,255,255,0.25)" stroke-width="1"/>\n'
        out += text(x_center, yy - level_h/2 + 6, labels[i], size=18, color=WHITE, weight=900)
        if sub_labels:
            out += text(x_center, yy - level_h - 8, sub_labels[i], size=11.5, color="rgba(255,255,255,0.55)")
    return out


def table_grid(x, y, w, row_h, headers, rows, col_widths=None, header_color=GOLD,
               font_size=13, zebra=True, header_size=13):
    """جدول ساده‌ی چندستونی با رأس طلایی و ردیف‌های زبرا؛ col_widths نسبت‌هاست (جمع=۱).
    ترتیب ستون‌ها راست‌به‌چپ است (ستون اولِ آرایه، راست‌ترین ستون) — مطابق قاعده‌ی جدول فارسی."""
    n_cols = len(headers)
    if col_widths is None:
        col_widths = [1 / n_cols] * n_cols
    col_px = [w * cwf for cwf in col_widths]
    # محاسبه‌ی x چپِ هر ستون از راست به چپ (ستون ۰ در راست‌ترین موقعیت قرار می‌گیرد)
    col_left = [0] * n_cols
    cursor = x + w
    for i in range(n_cols):
        cursor -= col_px[i]
        col_left[i] = cursor
    out = ""
    out += f'<rect x="{x}" y="{y}" width="{w}" height="{row_h}" rx="6" fill="rgba(212,175,55,0.12)"/>\n'
    for i, h_ in enumerate(headers):
        out += text(col_left[i] + col_px[i] / 2, y + row_h / 2 + header_size * 0.35, h_, size=header_size, color=header_color, weight=700)
    # body rows
    for r, row in enumerate(rows):
        ry = y + row_h * (r + 1)
        if zebra and r % 2 == 1:
            out += f'<rect x="{x}" y="{ry}" width="{w}" height="{row_h}" fill="rgba(255,255,255,0.02)"/>\n'
        for i, cell in enumerate(row):
            color = cell[1] if isinstance(cell, tuple) else "rgba(255,255,255,0.85)"
            val = cell[0] if isinstance(cell, tuple) else cell
            out += text(col_left[i] + col_px[i] / 2, ry + row_h / 2 + font_size * 0.35, val, size=font_size, color=color, weight=500 if i == 0 else 400)
        out += f'<line x1="{x}" y1="{ry+row_h}" x2="{x+w}" y2="{ry+row_h}" stroke="rgba(255,255,255,0.05)"/>\n'
    return out, y + row_h * (len(rows) + 1)


def vertical_flow(x_center, y_top, box_w, box_h, gap, steps, colors=None):
    """جریان عمودی مراحل شماره‌گذاری‌شده (مثل زنجیره‌ی نهادی هشت‌مرحله‌ای)."""
    out = ""
    n = len(steps)
    colors = colors or [NAVY2] * n
    for i, s in enumerate(steps):
        yy = y_top + i * (box_h + gap)
        out += glass_card(x_center - box_w/2, yy, box_w, box_h, rx=10, cls="glass2", shadow=False)
        out += f'<circle cx="{x_center + box_w/2 - 24}" cy="{yy+box_h/2}" r="15" fill="{GOLD}"/>\n'
        out += text(x_center + box_w/2 - 24, yy + box_h/2 + 5, fa_num(i+1), size=15, color=NAVY, weight=900)
        out += text(x_center - 20, yy + box_h/2 + 5, s, size=14.5, color=WHITE, weight=600, anchor="middle")
        if i < n - 1:
            out += f'<line x1="{x_center}" y1="{yy+box_h}" x2="{x_center}" y2="{yy+box_h+gap}" stroke="{GOLD}" stroke-width="2" opacity="0.5"/>\n'
    return out, y_top + n * (box_h + gap)


def timeline_periods(x, y, w, segs, y_labels_above=True):
    """نوار زمانی افقی رنگی با برچسب سال‌های مرزی و عنوان دوره‌ها (segs: [(width_frac,label,color,year_start)])."""
    out = ""
    cx = x
    total_w = w
    bar_h = 46
    for i, (frac, label, color, yr) in enumerate(segs):
        sw = total_w * frac
        out += f'<rect x="{cx:.1f}" y="{y}" width="{sw:.1f}" height="{bar_h}" fill="{color}" opacity="0.75"/>\n'
        out += text(cx + sw/2, y + bar_h/2 + 6, label, size=14, color=WHITE, weight=800)
        out += text(cx, y + bar_h + 22, str(yr), size=12, color="rgba(255,255,255,0.55)", anchor="middle")
        cx += sw
    out += text(cx, y + bar_h + 22, "۱۴۰۳", size=12, color="rgba(255,255,255,0.55)", anchor="middle")
    return out
