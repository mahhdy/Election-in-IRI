# -*- coding: utf-8 -*-
"""۱۲ اسلاید اینستاگرامی (کاروسل تبلیغاتی) — با تکنیک‌های روان‌شناسی ترغیب: گیرایی کنجکاوی،
تشدید تدریجی، آشکارسازی مکانیسم، وارونگیِ باور، و فراخوان به کنش."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from insta_toolkit import *

TOTAL = 12


def base(tag_label, tag_color=RED):
    body = base_card()
    body += tag(tag_label, color=tag_color)
    return body


# ۱) قلاب: پرسشِ برانگیزاننده -----------------------------------------------
def i01():
    body = base_card()
    body += tag("سؤالی که کمتر کسی صادقانه پاسخ می‌دهد", color=RED)
    body += headline(["آیا رأیِ شما", "واقعاً چیزی را", "تغییر می‌دهد؟"], y=390, size=64)
    body += gold_rule(y=590)
    body += subhead(["۴۶ سال، ۱۴ انتخاباتِ ریاست‌جمهوری،", "و یک پاسخِ داده‌شده با داده—نه شعار"], y=650, size=26)
    body += bottom_line(["یک تحلیلِ کاملِ نهادی از {H}نهادِ انتخابات{/H} در ایران"], y=940, size=22)
    body += page_no(1, TOTAL)
    return body


# ۲) شوکِ آماری: سقوطِ مشارکت ------------------------------------------------
def i02():
    body = base_card()
    body += tag("شکستِ مشارکت", color=RED)
    body += text(IW/2, 210, "از", size=22, color="rgba(255,255,255,0.7)")
    body += multiline(IW/2, 300, ["۸۰٪  →  ۴۰٪"], size=78, color=GOLD, weight=900)
    body += subhead(["روندِ مشارکتِ رسمی در انتخاباتِ", "ریاست‌جمهوری از ۱۳۷۶ تا ۱۴۰۳"], y=430, size=24)
    body += bars_row(160, 560, 760, 260, ["۱۳۷۶", "۱۳۸۸", "۱۴۰۰", "۱۴۰۳"], [80, 85, 49, 45], 100,
                      [GREEN, GREEN, RED, RED])
    body += bottom_line(["در ۲۸ سال، مشارکتِ رسمی", "{H}نیمی از مقدارِ اوجِ خود{/H} را از دست داد"], y=910, size=22)
    body += page_no(2, TOTAL)
    return body


# ۳) صدای خاموشِ اعتراض -------------------------------------------------------
def i03():
    body = base_card()
    body += tag("مشارکتِ اعتراضی", color=ORANGE)
    body += multiline(IW/2, 400, ["+۳ میلیون"], size=88, color=GOLD, weight=900)
    body += subhead(["رأیِ سفید یا باطل در انتخاباتِ ۱۴۰۰", "رقمی بی‌سابقه در تاریخِ ایران"], y=500, size=25)
    body += gold_rule(y=600)
    body += subhead(["مردمی که به پایِ صندوق رفتند،", "اما پیامِ اعتراضِ خود را نیز ثبت کردند"], y=660, size=23)
    body += bottom_line(["وقتی اعتراض، تنها زبانِ باقی‌مانده برای", "{H}گفت‌وگو با قدرت{/H} می‌شود"], y=940, size=22)
    body += page_no(3, TOTAL)
    return body


# ۴) آشکارسازیِ مکانیسم -------------------------------------------------------
def i04():
    body = base_card()
    body += tag("مکانیسمِ پنهان", color=RED)
    body += headline(["یک کلمه که", "میدانِ رقابت را", "تعریف می‌کند"], y=330, size=52)
    body += gold_rule(y=520)
    body += stat_box(160, 570, 340, 200, "استطلاعی", "نظارتِ گزارش‌دهنده (تفسیرِ اولیه)", color=BLUE, value_size=30, label_size=14)
    body += stat_box(580, 570, 340, 200, "استصوابی", "دروازه‌بانِ الزامیِ رقابت (از دهه‌ی ۶۰)", color=RED, value_size=30, label_size=14)
    body += bottom_line(["یک چرخشِ تفسیری، بدونِ تغییرِ", "{H}یک کلمه در قانونِ اساسی{/H}"], y=920, size=21)
    body += page_no(4, TOTAL)
    return body


# ۵) نقطه‌ی عطف ---------------------------------------------------------------
def i05():
    body = base_card()
    body += tag("نقطه‌ی عطف، مرداد ۱۳۶۸", color=GOLD)
    body += headline(["شبی که موازنه‌ی", "قدرت تغییر کرد"], y=360, size=54)
    body += gold_rule(y=490)
    items = ["حذفِ نخست‌وزیری", "افزودنِ «مطلقه» به ولایتِ فقیه", "تأسیسِ مجمعِ تشخیصِ مصلحت"]
    y = 550
    for it in items:
        body += text(IW/2, y, f"◈  {it}", size=25, color=WHITE, weight=600)
        y += 62
    body += bottom_line(["بازنگریِ قانونِ اساسی که هرگز", "{H}به رأیِ مردم بازنگشت{/H}"], y=940, size=21)
    body += page_no(5, TOTAL)
    return body


# ۶) وارونگیِ باور: از اوج تا حضیض --------------------------------------------
def i06():
    body = base_card()
    body += tag("افولِ یک باور", color=RED)
    body += headline(["سقوطِ امیدِ", "۱۳۷۶"], y=340, size=62)
    body += subhead(["مشارکتِ ۸۰٪ در «دوم خرداد» به ۴۹٪", "در انتخاباتِ ۱۴۰۰ رسید"], y=460, size=24)
    # خط زمانی نزولی مثل نمونه عراق
    pts = [("۱۳۷۶", 80, GREEN), ("۱۳۸۸", 85, GREEN), ("۱۴۰۰", 49, RED), ("۱۴۰۳", 45, RED)]
    x0, x1 = 160, 920
    y_top, y_bot = 580, 780
    n = len(pts)
    for i, (yr, val, col) in enumerate(pts):
        x = x0 + i * (x1 - x0) / (n - 1)
        yy = y_bot - (val / 100) * (y_bot - y_top)
        if i > 0:
            px = x0 + (i-1) * (x1 - x0) / (n - 1)
            pv = pts[i-1][1]
            pyy = y_bot - (pv/100) * (y_bot - y_top)
            body += f'<line x1="{px:.1f}" y1="{pyy:.1f}" x2="{x:.1f}" y2="{yy:.1f}" stroke="{GOLD}" stroke-width="4"/>\n'
        body += f'<circle cx="{x:.1f}" cy="{yy:.1f}" r="12" fill="{col}"/>\n'
        body += text(x, yy-24, f"{fa_num(val)}٪", size=22, color=col, weight=900)
        body += text(x, y_bot+40, yr, size=18, color="rgba(255,255,255,0.6)")
    body += bottom_line(["مردمِ ایران خیلی زود از", "{H}«ناکامی‌ها»{/H} بیزار شدند"], y=940, size=22)
    body += page_no(6, TOTAL)
    return body


# ۷) دام: مشروعیتِ دوگانه ------------------------------------------------------
def i07():
    body = base_card()
    body += tag("درسِ بزرگ", color=RED)
    body += headline(["حتی اگر", "«درست» رأی دهید..."], y=340, size=50)
    body += gold_rule(y=470)
    body += subhead(["رهبری، شورای نگهبان، صداوسیما،", "و سپاه—هرگز به رأیِ شما وابسته نیستند"], y=530, size=24)
    body += stat_box(160, 650, 760, 170, "۴ نهادِ کلیدی", "غیرمنتخب اما تعیین‌کننده در سیاستِ کلان", color=RED, value_size=34, label_size=15)
    body += bottom_line(["ساختارِ «مشروعیتِ دوگانه»:", "{H}دو ستونِ موازیِ قدرت{/H}"], y=920, size=22)
    body += page_no(7, TOTAL)
    return body


# ۸) بازتعریف: نه تمامیت‌خواه، نه دموکراسی -------------------------------------
def i08():
    body = base_card()
    body += tag("پرسشِ محوریِ کتاب", color=GOLD)
    body += headline(["نه تمامیت‌خواهیِ", "کلاسیک،", "نه دموکراسی"], y=330, size=48)
    body += gold_rule(y=540)
    body += subhead(["یک سومین مقوله که کمتر کسی", "درباره‌اش درست حرف می‌زند"], y=600, size=24)
    body += stat_box(160, 700, 760, 150, "اقتدارگراییِ دینی-انتخاباتی", "کثرت‌گراییِ محدود، نه صفر و نه کامل", color=BLUE, value_size=24, label_size=14)
    body += bottom_line(["واقعیتی که هم مخالفان و هم", "{H}موافقانِ نظام{/H} کمتر بازگو می‌کنند"], y=930, size=20)
    body += page_no(8, TOTAL)
    return body


# ۹) ابزار مصادره یا میدان واقعی؟ ----------------------------------------------
def i09():
    body = base_card()
    body += tag("پاسخِ دوسطحی", color=GOLD)
    body += headline(["ابزارِ مصادره،", "یا میدانِ", "کشمکشِ واقعی؟"], y=330, size=48)
    body += gold_rule(y=540)
    body += subhead(["پاسخِ این کتاب: هر دو—", "بسته به دوره، و بسته به سطحِ نگاه"], y=600, size=25)
    body += bottom_line(["نه یک پاسخِ ساده برایِ", "{H}۴۶ سالِ پیچیده{/H}"], y=930, size=22)
    body += page_no(9, TOTAL)
    return body


# ۱۰) درسِ بزرگِ عاملیت --------------------------------------------------------
def i10():
    body = base_card()
    body += tag("درسِ عاملیت", color=GREEN)
    body += headline(["آزادی،", "هدیه نیست؛", "ساختنی است"], y=340, size=58)
    body += gold_rule(y=560)
    body += subhead(["حتی زیرِ فشارِ حداکثری، مسئولیتِ", "نهاییِ سرنوشتِ جمعی نزدِ خودِ ماست"], y=620, size=24)
    body += bottom_line(["از {H}جامعه‌ی اعتراضی{/H} به {H}جامعه‌ی جنبشی{/H}؛", "این مسیرِ پیشِ‌روست"], y=930, size=20)
    body += page_no(10, TOTAL)
    return body


# ۱۱) اثباتِ اجتماعی: آمارِ کتاب -----------------------------------------------
def i11():
    body = base_card()
    body += tag("درونِ کتاب", color=GOLD)
    body += multiline(IW/2, 260, ["حقیقت در ۸ فصل"], size=52, color=GOLD, weight=900)
    body += subhead(["مدل‌ها، داده‌ها، و تحلیل‌های عمیق", "برایِ فهمِ نهادِ انتخابات در ایران"], y=340, size=22)
    body += stat_box(150, 460, 350, 190, "۵۱+", "نمودار و جدولِ مستند", color=GOLD, value_size=46)
    body += stat_box(580, 460, 350, 190, "۴۶", "سالِ تاریخِ بررسی‌شده", color=BLUE, value_size=46)
    body += stat_box(150, 680, 350, 190, "۷", "دوره‌ی تاریخیِ متمایز", color=GREEN, value_size=46)
    body += stat_box(580, 680, 350, 190, "۱", "مدلِ اختصاصیِ ارزیابی", color=RED, value_size=46)
    body += bottom_line(["به همراهِ واژه‌نامه، نمایه، و", "{H}کتاب‌شناسیِ تحلیلی{/H}"], y=940, size=19)
    body += page_no(11, TOTAL)
    return body


# ۱۲) فراخوان به کنش -----------------------------------------------------------
def i12():
    body = base_card(border_glow=GOLD)
    body += tag("همین حالا", color=GREEN)
    body += headline(["کتاب را", "کامل بخوانید"], y=380, size=64)
    body += gold_rule(y=520)
    body += subhead(["نهادِ انتخابات در جمهوریِ اسلامیِ ایران", "یک تحلیلِ نهادی، تاریخی، و تطبیقیِ کامل"], y=590, size=25)
    # دکمه فراخوان
    bw, bh = 420, 90
    bx, by = (IW-bw)/2, 760
    body += f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="{bh/2}" fill="{GOLD}"/>\n'
    body += text(IW/2, by+bh/2+12, "برای دریافتِ کتاب پیام دهید", size=26, color=NAVY, weight=800)
    body += text(IW/2, 900, "نویسنده: مهدی سالم", size=22, color="rgba(255,255,255,0.7)")
    body += page_no(12, TOTAL)
    return body


SLIDE_FUNCS = [i01, i02, i03, i04, i05, i06, i07, i08, i09, i10, i11, i12]
SLUGS = ["hook-question", "turnout-collapse", "protest-votes", "oversight-mechanism",
         "1368-turning-point", "hope-to-collapse", "dual-legitimacy-trap", "third-category",
         "instrument-or-contest", "agency-lesson", "book-proof", "cta"]
