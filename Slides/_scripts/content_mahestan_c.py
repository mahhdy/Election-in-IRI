# -*- coding: utf-8 -*-
"""سریِ ج — «مدلِ FTIEQM: چگونه کیفیتِ یک انتخابات را بسنجیم؟» (۱۰ اسلاید، فصل ۳)"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from mahestan_toolkit import *

SERIES = "مدلِ FTIEQM"
TOTAL = 10


def c01():
    body = base_bg()
    body += top_badge(SERIES, 1, TOTAL)
    body += icon("scale", IW/2, 290, r=95, color=AMBER)
    body += title_block(["چگونه کیفیتِ یک", "انتخابات را بسنجیم؟"], y=430, size=42, line_height=56)
    body += rcard(90, 560, IW-180, 190)
    dl, _ = wrapped_text(IW/2, 620, "مدلِ اختصاصیِ FTIEQM: پنج سطح، بیست شاخص، یک امتیازِ کل", size=24, color="rgba(255,255,255,0.85)", max_chars=28, line_height=37)
    body += dl
    body += text(IW/2, 790, "بر پایه‌ی فصلِ سومِ کتاب", size=17, color="rgba(255,255,255,0.5)")
    body += footer_page(1, TOTAL)
    return body


def c02():
    body = base_bg()
    body += top_badge(SERIES, 2, TOTAL)
    body += title_block(["چرا میانگینِ ساده", "کافی نیست؟"], y=155, size=34, line_height=46)
    body += contrast_pair(IW/2, 270, 420, 460, 40,
        (RED, "x", "میانگینِ ساده", "نظامی با رأی‌گیریِ سالم اما صلاحیت‌سنجیِ حذفی، می‌تواند نمره‌ی بالا بگیرد"),
        (TEAL, "check", "ضریبِ تنگنا", "ضعیف‌ترین سطح، کلِ امتیاز را به نسبتِ ضعفِ خود جریمه می‌کند"))
    body += footer_page(2, TOTAL)
    return body


LEVELS = [
    ("L۱", "بسترهای پیشا-انتخاباتی", "چارچوبِ حقوقی، استقلالِ نهادِ مجری، ثبت‌نامِ رأی‌دهندگان، صلاحیت‌سنجیِ نامزدها", TEAL, "doc"),
    ("L۲", "فضایِ رقابتی-رسانه‌ای", "آزادیِ رسانه، مناظره، تأمینِ مالیِ شفاف، تشکل‌های مدنی و حزبی", PINK, "eye"),
    ("L۳", "فرایندِ رأی‌گیری", "امنیت و آزادیِ رأی‌دهی، محرمانگیِ آرا، شمارش و اعلامِ نتایج، نظارتِ مستقل", AMBER, "ballot"),
    ("L۴", "پسا-انتخاباتی", "حل‌وفصلِ اختلافات، تأییدِ اعتبارنامه‌ها، انتقالِ قدرت، پاسخ‌گوییِ منتخبین", PURPLE, "gavel"),
    ("L۵", "فرا-نهادی/ساختاری", "حاکمیتِ قانون، تفکیکِ قوا، جامعه‌ی مدنیِ فعال، فرهنگِ سیاسیِ دموکراتیک", LIME, "bank"),
]


def make_level_slide(idx, n):
    code, name, desc, color, ic = LEVELS[idx]
    def fn():
        body = base_bg()
        body += top_badge(SERIES, n, TOTAL)
        body += text(IW/2, 130, f"سطحِ {fa_num(idx+1)} از ۵ — {code}", size=19, color=color, weight=700)
        body += title_block([name], y=190, size=36, line_height=46)
        body += desc_card(IW/2, 280, 800, 500, ic, color, "چهار زیرشاخصِ این سطح", desc, desc_size=20.5, title_size=23)
        body += footer_page(n, TOTAL)
        return body
    return fn


c03 = make_level_slide(0, 3)
c04 = make_level_slide(1, 4)
c05 = make_level_slide(2, 5)
c06 = make_level_slide(3, 6)
c07 = make_level_slide(4, 7)


def c08():
    body = base_bg()
    body += top_badge(SERIES, 8, TOTAL)
    body += title_block(["فرمولِ تجمیع"], y=170, size=38)
    body += rcard(90, 250, IW-180, 200)
    body += text(IW/2, 330, "OS = (Σ wₖ·Lₖ) × ضریبِ تنگنا", size=30, color=GOLD, weight=900)
    body += text(IW/2, 390, "امتیازِ کل = میانگینِ وزنیِ پنج سطح", size=20, color="rgba(255,255,255,0.7)")
    body += text(IW/2, 425, "× جریمه‌ی ضعیف‌ترین حلقه", size=20, color="rgba(255,255,255,0.7)")
    items = [
        (AMBER, "۰٫۲۵", "بسترهای پیشا-انتخاباتی"),
        (TEAL, "۰٫۲۰", "فضایِ رقابتی-رسانه‌ای"),
        (PINK, "۰٫۱۵", "فرایندِ رأی‌گیری"),
    ]
    y = 490
    for color, w, label in items:
        body += rcard(90, y, IW-180, 90, rx=16)
        body += text(150, y+55, w, size=26, color=color, weight=900, anchor="start")
        body += text(280, y+55, label, size=19, color="rgba(255,255,255,0.82)", anchor="start")
        y += 105
    body += footer_page(8, TOTAL)
    return body


def c09():
    body = base_bg()
    body += top_badge(SERIES, 9, TOTAL)
    body += title_block(["نگاشتِ امتیاز به گونه"], y=160, size=36)
    bands = [
        ("۴٫۰۱ – ۵٫۰۰", "اعلی (بنیان‌گذارانه)", LIME),
        ("۳٫۰۱ – ۴٫۰۰", "کارآمد با نقصِ جزئی", TEAL),
        ("۱٫۸۱ – ۳٫۰۰", "نیمه‌رقابتی", AMBER),
        ("۱٫۰۰ – ۱٫۸۰", "صوری/نمایشی", RED),
    ]
    y = 260
    for rng, label, color in bands:
        body += bottom_bar_card(90, y, IW-180, 130, color)
        body += text(150, y+55, rng, size=26, color=color, weight=900, anchor="start")
        body += text(150, y+95, label, size=20, color="rgba(255,255,255,0.85)", anchor="start")
        y += 150
    body += footer_page(9, TOTAL)
    return body


def c10():
    body = base_bg()
    body += top_badge(SERIES, 10, TOTAL)
    body += icon("book", IW/2, 260, r=85, color=AMBER)
    body += title_block(["کتاب را کامل بخوانید"], y=400, size=42)
    body += rcard(90, 460, IW-180, 210)
    dl, _ = wrapped_text(IW/2, 520, "کاربستِ کاملِ مدلِ FTIEQM بر هفت دوره‌ی تاریخِ ایران، در فصلِ هشتمِ کتاب آمده است", size=23, color="rgba(255,255,255,0.85)", max_chars=26, line_height=36)
    body += dl
    bw, bh = 480, 90
    bx, by = (IW-bw)/2, 720
    body += f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="{bh/2}" fill="{AMBER}"/>\n'
    body += text(IW/2, by+bh/2+11, "برای دریافتِ کتاب پیام دهید", size=24, color=INK, weight=800)
    body += text(IW/2, 880, "نویسنده: مهدی سالم", size=20, color="rgba(255,255,255,0.65)")
    body += footer_page(10, TOTAL)
    return body


SLIDE_FUNCS = [c01, c02, c03, c04, c05, c06, c07, c08, c09, c10]
SLUGS = ["cover", "why-bottleneck", "level-1", "level-2", "level-3", "level-4", "level-5",
         "formula", "score-bands", "cta"]
