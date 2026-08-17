# -*- coding: utf-8 -*-
"""سریِ د — «نقاطِ عطف و واقعیت‌های انکارناپذیرِ انتخابات در ایران» (۱۰ اسلاید، فصل‌های ۴، ۶ و پیوستِ ت)"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from mahestan_toolkit import *

SERIES = "نقاطِ عطف"
TOTAL = 10


def d01():
    body = base_bg()
    body += top_badge(SERIES, 1, TOTAL)
    body += icon("signpost", IW/2, 290, r=95, color=RED)
    body += title_block(["پنج لحظه‌ای که مسیرِ", "انتخابات را تغییر داد"], y=430, size=38, line_height=52)
    body += rcard(90, 570, IW-180, 180)
    dl, _ = wrapped_text(IW/2, 630, "نقاطِ عطفِ حقوقی-رویه‌ایِ نهادِ انتخابات در جمهوری اسلامی ایران", size=23, color="rgba(255,255,255,0.85)", max_chars=28, line_height=35)
    body += dl
    body += text(IW/2, 790, "بر پایه‌ی فصل‌های ۴، ۶ و پیوستِ «نقاطِ عطف»", size=16.5, color="rgba(255,255,255,0.5)")
    body += footer_page(1, TOTAL)
    return body


def d02():
    body = base_bg()
    body += top_badge(SERIES, 2, TOTAL)
    body += title_block(["دو نوعِ مهندسیِ انتخابات"], y=165, size=34)
    body += contrast_pair(IW/2, 260, 420, 470, 40,
        (AMBER, "doc", "مهندسیِ پیشینی", "کنترلِ ورودی‌ها؛ ردِ صلاحیتِ گسترده پیش از رأی‌گیری"),
        (RED, "eye", "مهندسیِ پسینی", "دست‌کاری در شمارش یا اعلامِ نتیجه، پس از رأی‌گیری"))
    body += footer_page(2, TOTAL)
    return body


POINTS = [
    ("نظارتِ استصوابی", "اواخرِ دهه‌ی ۱۳۶۰", "چرخشِ تفسیریِ شورای نگهبان: از نظارتِ گزارش‌دهنده به دروازه‌بانِ الزامیِ ورود به رقابت — بدونِ تغییرِ یک کلمه در قانونِ اساسی", TEAL, "eye"),
    ("بازنگریِ قانونِ اساسی", "مرداد ۱۳۶۸", "حذفِ نخست‌وزیری، افزودنِ «مطلقه» به ولایتِ فقیه، و تأسیسِ مجمعِ تشخیصِ مصلحت", PINK, "gavel"),
    ("تفسیرِ اصلِ ۵۹", "دهه‌های اخیر", "الزامِ تأییدِ شورای نگهبان حتی برای برگزاریِ همه‌پرسی — یکی از دلایلِ کمیابیِ آن در ۴۶ سال", AMBER, "doc"),
    ("موج‌هایِ ردِ صلاحیت", "۱۳۸۳ ، ۱۳۹۸ ، ۱۴۰۰", "تنگ‌ترشدنِ مستمرِ میدانِ رقابتِ رسمی؛ حذفِ نمایندگانِ وقت و چهره‌های شاخصِ میانه‌رو", RED, "x"),
    ("سانحه‌ی بالگرد", "اردیبهشت ۱۴۰۳", "درگذشتِ رئیسی و برگزاریِ نخستین انتخاباتِ اضطراریِ تاریخِ جمهوری اسلامی", PURPLE, "flag"),
]


def make_point_slide(idx, n):
    name, date, desc, color, ic = POINTS[idx]
    def fn():
        body = base_bg()
        body += top_badge(SERIES, n, TOTAL)
        body += text(IW/2, 130, f"نقطه‌ی عطفِ {fa_num(idx+1)} از ۵", size=19, color=color, weight=700)
        body += title_block([name], y=185, size=36, line_height=46)
        body += text(IW/2, 230, date, size=21, color=color, weight=700)
        body += desc_card(IW/2, 290, 800, 480, ic, color, "چرا اهمیت دارد؟", desc, desc_size=20, title_size=23)
        body += footer_page(n, TOTAL)
        return body
    return fn


d03 = make_point_slide(0, 3)
d04 = make_point_slide(1, 4)
d05 = make_point_slide(2, 5)
d06 = make_point_slide(3, 6)
d07 = make_point_slide(4, 7)


def d08():
    body = base_bg()
    body += title_block(["دولتِ پنهان: چهار نهادِ", "غیرمنتخبِ کلیدی"], y=150, size=32, line_height=44)
    body += top_badge(SERIES, 8, TOTAL)
    items = [
        (1, TEAL, "رهبری و بیتِ رهبری", "فرماندهیِ کل قوا؛ نصبِ فقهای شورای نگهبان"),
        (2, RED, "سپاهِ پاسداران", "نفوذ در اقتصاد، رسانه، و مهندسیِ اجتماعیِ انتخابات"),
        (3, AMBER, "بنیادهای اقتصادی", "زیرِ نظرِ رهبری، نه دولتِ منتخب"),
        (4, PURPLE, "صداوسیما", "رئیسِ آن منصوبِ رهبری است، نه دولت یا مجلس"),
    ]
    cw, ch = 430, 260
    x0, y0 = 95, 240
    for i, (n, color, t, d) in enumerate(items):
        r, c = divmod(i, 2)
        x = x0 + c * (cw + 30)
        y = y0 + r * (ch + 25)
        body += principle_card(x, y, cw, ch, n, color, t, d, desc_size=15.5, title_size=19)
    body += footer_page(8, TOTAL)
    return body


def d09():
    body = base_bg()
    body += top_badge(SERIES, 9, TOTAL)
    body += title_block(["صدای خاموشِ اعتراض"], y=180, size=38)
    body += icon("x", IW/2, 320, r=80, color=RED)
    body += text(IW/2, 445, "+۳ میلیون", size=64, color=RED, weight=900)
    body += rcard(90, 500, IW-180, 230)
    dl, _ = wrapped_text(IW/2, 565, "رأیِ سفید یا باطل در انتخاباتِ ۱۴۰۰ — رقمی بی‌سابقه، در کنارِ مشارکتِ رسمیِ ۴۹ درصدی", size=22, color="rgba(255,255,255,0.85)", max_chars=27, line_height=34)
    body += dl
    body += footer_page(9, TOTAL)
    return body


def d10():
    body = base_bg()
    body += top_badge(SERIES, 10, TOTAL)
    body += icon("book", IW/2, 260, r=85, color=RED)
    body += title_block(["کتاب را کامل بخوانید"], y=400, size=42)
    body += rcard(90, 460, IW-180, 210)
    dl, _ = wrapped_text(IW/2, 520, "شرحِ کاملِ نقاطِ عطف، دولتِ پنهان، و مشارکتِ اعتراضی در فصل‌های ۴ و ۶ و پیوستِ «نقاطِ عطف» آمده است", size=21, color="rgba(255,255,255,0.85)", max_chars=30, line_height=32)
    body += dl
    bw, bh = 480, 90
    bx, by = (IW-bw)/2, 720
    body += f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="{bh/2}" fill="{RED}"/>\n'
    body += text(IW/2, by+bh/2+11, "برای دریافتِ کتاب پیام دهید", size=24, color=WHITE, weight=800)
    body += text(IW/2, 880, "نویسنده: مهدی سالم", size=20, color="rgba(255,255,255,0.65)")
    body += footer_page(10, TOTAL)
    return body


SLIDE_FUNCS = [d01, d02, d03, d04, d05, d06, d07, d08, d09, d10]
SLUGS = ["cover", "two-engineering-types", "point-oversight", "point-1368-revision",
         "point-article59", "point-disqualification-waves", "point-2024-crash",
         "deep-state-grid", "protest-votes", "cta"]
