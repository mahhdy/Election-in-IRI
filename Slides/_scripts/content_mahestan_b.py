# -*- coding: utf-8 -*-
"""سریِ ب — «دوره‌شناسیِ هفت‌گانه‌ی انتخابات در جمهوری اسلامی ایران» (۱۰ اسلاید، فصل‌های ۷ و ۸)"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from mahestan_toolkit import *

SERIES = "دوره‌شناسیِ ایران"
TOTAL = 10


def os_chip(cx, y, score, color):
    out = f'<rect x="{cx-95}" y="{y}" width="190" height="56" rx="28" fill="{color}22" stroke="{color}" stroke-width="1.6"/>\n'
    out += text(cx, y + 37, f"امتیازِ OS: {fa_num(score)}", size=20, color=color, weight=800)
    return out


def b01():
    body = base_bg()
    body += top_badge(SERIES, 1, TOTAL)
    body += icon("calendar", IW/2, 290, r=95, color=PURPLE)
    body += title_block(["هفت دوره،", "یک مسیرِ ناهموار"], y=430, size=48, line_height=62)
    body += rcard(90, 560, IW-180, 190)
    dl, _ = wrapped_text(IW/2, 620, "دوره‌شناسیِ ۴۶ سالِ نهادِ انتخابات در جمهوری اسلامی ایران — از انقلاب تا امروز", size=24, color="rgba(255,255,255,0.85)", max_chars=26, line_height=37)
    body += dl
    body += text(IW/2, 790, "بر پایه‌ی فصل‌های ۷ و ۸ کتاب", size=17, color="rgba(255,255,255,0.5)")
    body += footer_page(1, TOTAL)
    return body


def b02():
    body = base_bg()
    body += top_badge(SERIES, 2, TOTAL)
    body += title_block(["معیارِ تفکیکِ دوره‌ها"], y=165, size=36)
    items = [
        (1, TEAL, "رقابتِ نخبگان", "شدت و ماهیتِ رقابت درونِ حاکمیت"),
        (2, PINK, "فضایِ رسانه‌ای-مدنی", "میزانِ بازبودنِ گفت‌وگوی عمومی"),
        (3, AMBER, "رویکردِ صلاحیت‌سنجی", "سخت‌گیری یا انعطافِ نظارتِ استصوابی"),
    ]
    y = 260
    for n, color, t, d in items:
        body += principle_card(90, y, IW-180, 190, n, color, t, d, desc_size=18)
        y += 215
    body += footer_page(2, TOTAL)
    return body


PERIODS = [
    ("انقلابی", "۱۳۵۸ – ۱۳۶۰", "تکثرِ نسبیِ جریان‌ها؛ حذفِ تدریجیِ رقبای غیراسلام‌گرا", "۱٫۹۶", AMBER, "flag"),
    ("جنگ", "۱۳۶۰ – ۱۳۶۸", "بسیجِ ملیِ جنگی؛ تک‌صداییِ شدید و حذفِ اپوزیسیون", "۱٫۳۰", RED, "shield"),
    ("سازندگی", "۱۳۶۸ – ۱۳۷۶", "بازسازیِ اقتصادی پس از جنگ؛ رقابتِ درون‌جناحی", "۲٫۳۳", AMBER, "bank"),
    ("اصلاحات", "۱۳۷۶ – ۱۳۸۴", "اوجِ مشارکت (۸۰٪)؛ رونقِ بی‌سابقه‌ی مطبوعات", "۳٫۳۵", LIME, "check"),
    ("بازگشتِ محافظه‌کاری", "۱۳۸۴ – ۱۳۹۲", "پوپولیسمِ اقتصادی؛ بحرانِ مشروعیتِ ۱۳۸۸", "۱٫۶۷", RED, "x"),
    ("میانه‌روی", "۱۳۹۲ – ۱۴۰۰", "برجام (۱۳۹۴)؛ اعتراضاتِ دی ۹۶ و آبان ۹۸", "۱٫۹۶", AMBER, "doc"),
    ("تحکیم/انسداد", "۱۴۰۰ – اکنون", "یک‌دست‌سازیِ قوا؛ کمترین مشارکتِ تاریخِ ایران", "۱٫۰۰", RED, "eye"),
]


def make_period_slide(idx, n):
    name, years, desc, os_score, color, ic = PERIODS[idx]
    def fn():
        body = base_bg()
        body += top_badge(SERIES, n, TOTAL)
        body += text(IW/2, 130, f"دوره‌ی {fa_num(idx+1)} از ۷", size=19, color="rgba(255,255,255,0.5)")
        body += title_block([name], y=180, size=42)
        body += text(IW/2, 225, years, size=22, color=color, weight=700)
        body += desc_card(IW/2, 290, 800, 470, ic, color, "ویژگیِ کلیدیِ دوره", desc, desc_size=21, title_size=23)
        body += os_chip(IW/2, 790, os_score, color)
        body += footer_page(n, TOTAL)
        return body
    return fn


b03 = make_period_slide(0, 3)
b04 = make_period_slide(1, 4)
b05 = make_period_slide(2, 5)
b06 = make_period_slide(3, 6)
b07 = make_period_slide(4, 7)
b08 = make_period_slide(5, 8)
b09 = make_period_slide(6, 9)


def b10():
    body = base_bg()
    body += top_badge(SERIES, 10, TOTAL)
    body += title_block(["یک الگویِ موج‌مانند،", "نه یک روندِ یکنواخت"], y=160, size=36, line_height=50)
    body += callout(90, 300, IW-180, 220, "تنها یک‌بار—در دوره‌ی اصلاحات—نهادِ انتخابات از آستانه‌ی «کارآمد» عبور کرد؛ در دو نقطه (جنگ و انسدادِ کنونی) به آستانه‌ی «نمایشی» رسید", color=GOLD, size=22)
    body += rcard(90, 560, IW-180, 190)
    dl, _ = wrapped_text(IW/2, 620, "شرحِ کاملِ مدلِ FTIEQM و نمودارِ مسیرِ تحول، در کتاب آمده است", size=22, color="rgba(255,255,255,0.85)", max_chars=28, line_height=34)
    body += dl
    bw, bh = 480, 90
    bx, by = (IW-bw)/2, 800
    body += f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="{bh/2}" fill="{PURPLE}"/>\n'
    body += text(IW/2, by+bh/2+11, "برای دریافتِ کتاب پیام دهید", size=24, color=WHITE, weight=800)
    body += footer_page(10, TOTAL)
    return body


SLIDE_FUNCS = [b01, b02, b03, b04, b05, b06, b07, b08, b09, b10]
SLUGS = ["cover", "criteria", "period-revolutionary", "period-war", "period-reconstruction",
         "period-reform", "period-conservative-return", "period-moderation", "period-consolidation", "closing"]
