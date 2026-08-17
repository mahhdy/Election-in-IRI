# -*- coding: utf-8 -*-
"""سریِ الف — «شش رکنِ مفهومیِ نهادِ انتخابات» (۱۰ اسلاید، الهام از فصل‌های ۱ و ۲ کتاب)"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from mahestan_toolkit import *

SERIES = "نهادِ انتخابات"
TOTAL = 10


def a01():
    body = base_bg()
    body += top_badge(SERIES, 1, TOTAL)
    body += icon("ballot", IW/2, 300, r=95, color=TEAL)
    body += title_block(["نهادِ انتخابات چیست؟"], y=445, size=52)
    body += rcard(90, 510, IW-180, 200)
    dl, _ = wrapped_text(IW/2, 575, "شش رکنِ مفهومی که هر انتخاباتِ راستین باید داشته باشد؛ فراتر از رخدادِ یک‌روزه", size=25, color="rgba(255,255,255,0.85)", max_chars=24, line_height=39)
    body += dl
    body += text(IW/2, 745, "بر پایه‌ی فصل‌های ۱ و ۲ کتاب «نهادِ انتخابات در جمهوری اسلامی ایران»", size=17, color="rgba(255,255,255,0.5)")
    body += footer_page(1, TOTAL)
    return body


def a02():
    body = base_bg()
    body += top_badge(SERIES, 2, TOTAL)
    body += title_block(["سه رکنی که تفاوت را می‌سازد"], y=165, size=38)
    body += contrast_pair(IW/2, 250, 420, 480, 40,
        (RED, "x", "آیینِ تشریفاتی", "نتیجه از پیش تعیین‌شده؛ رقابتِ صوری و بی‌اثر بر ساختارِ قدرت"),
        (TEAL, "check", "نهادِ راستین", "رقابتِ مؤثر، اثرگذاریِ راستین، و تداومِ نهادیِ پاسخ‌گو"))
    body += footer_page(2, TOTAL)
    return body


def a03():
    body = base_bg()
    body += top_badge(SERIES, 3, TOTAL)
    title_txt = title_block(["تعریفِ کاریِ نهادِ انتخابات"], y=140, size=36)
    body += title_txt
    items = [
        (1, TEAL, "رقابتِ مؤثر", "حق رأی همگانی و برابر، محرمانگی و آزادیِ رأی، دسترسی به اطلاعات"),
        (2, PINK, "اثرگذاریِ راستین", "ادارهٔ فرایند توسط مرجعی بی‌طرف؛ گزینش باید بر قدرت اثرِ واقعی بگذارد"),
        (3, AMBER, "تداومِ نهادیِ پاسخ‌گو", "شفافیت، رسیدگی، و مصونیت از تحریف یا مداخله‌ی پسینی"),
    ]
    y = 210
    for n, color, t, d in items:
        body += principle_card(90, y, IW-180, 235, n, color, t, d, desc_size=18.5)
        y += 260
    body += footer_page(3, TOTAL)
    return body


def a04():
    body = base_bg()
    body += top_badge(SERIES, 4, TOTAL)
    body += title_block(["رأی‌دهنده‌ی آرمانی"], y=150, size=40)
    body += text(IW/2, 195, "بخشِ اول: استقلالِ رأی", size=22, color=TEAL, weight=700)
    body += desc_card(IW/2, 260, 780, 560, "people", TEAL, "استقلالِ رأی و فردیتِ سیاسیِ خودبنیاد",
                       "رأی‌دهنده باید بتواند، بدونِ هراس از تبعاتِ اجتماعی، اقتصادی یا امنیتی، انتخابی متفاوت از محیطِ پیرامونِ خود داشته باشد",
                       desc_size=22, title_size=25)
    body += footer_page(4, TOTAL)
    return body


def a05():
    body = base_bg()
    body += top_badge(SERIES, 5, TOTAL)
    body += title_block(["رأی‌دهنده‌ی آرمانی"], y=150, size=40)
    body += text(IW/2, 195, "بخشِ دوم: دغدغه‌مندی", size=22, color=PINK, weight=700)
    body += desc_card(IW/2, 260, 780, 560, "check", PINK, "احساسِ هم‌سرنوشتی",
                       "باور به این‌که سرنوشتِ شخصیِ فرد، به‌طور واقعی به نتیجه‌ی انتخابات گره خورده است — نه بی‌تفاوتیِ صرف",
                       desc_size=22, title_size=25)
    body += footer_page(5, TOTAL)
    return body


def a06():
    body = base_bg()
    body += top_badge(SERIES, 6, TOTAL)
    body += title_block(["رأی‌دهنده‌ی آرمانی"], y=150, size=40)
    body += text(IW/2, 195, "بخشِ سوم: آگاهیِ رقابتی", size=22, color=AMBER, weight=700)
    body += desc_card(IW/2, 260, 780, 560, "eye", AMBER, "آگاهی از استدلال‌های له و علیه",
                       "دسترسی به ایده‌ها و راه‌حل‌های رقیب، و شناختِ دلایلِ موافق و مخالفِ هر گزینه — نیازمندِ رسانه‌ی آزاد و فقدانِ سانسور",
                       desc_size=21, title_size=25)
    body += footer_page(6, TOTAL)
    return body


def a07():
    body = base_bg()
    body += top_badge(SERIES, 7, TOTAL)
    body += title_block(["زنجیره‌ی هفت‌حلقه‌ایِ", "فرایندِ انتخابات"], y=145, size=34, line_height=48)
    items = [
        "اطلاع‌رسانیِ پیشینی به شهروندان",
        "ثبت‌نامِ رأی‌دهندگان",
        "ثبت‌نام و صلاحیت‌سنجیِ نامزدها",
        "اجرای عملیاتِ رأی‌گیری",
        "نظارتِ مستقل بر روند",
        "رسیدگی به اعتراض و اصلاح",
        "تصویبِ نهاییِ نتیجه",
    ]
    body += numbered_list_card(90, 270, IW-180, 650, items, color=TEAL, item_size=23)
    body += footer_page(7, TOTAL)
    return body


def a08():
    body = base_bg()
    body += top_badge(SERIES, 8, TOTAL)
    body += title_block(["عقلانیتِ محدودِ رأی‌دهنده"], y=160, size=34)
    body += contrast_pair(IW/2, 250, 420, 480, 40,
        (VIOLET, "doc", "فرضِ آرمانی", "رأی‌دهنده با اطلاعاتِ کامل و بدونِ تورش، بهترین گزینه را انتخاب می‌کند"),
        (LIME, "check", "واقعیتِ شناختی", "عقلانیتِ کفایت‌طلب (سایمون) و نادانیِ عقلانی (داونز) — نهادهای میانجی این شکاف را پر می‌کنند"))
    body += footer_page(8, TOTAL)
    return body


def a09():
    body = base_bg()
    body += top_badge(SERIES, 9, TOTAL)
    body += title_block(["گونه‌شناسی: از الگوی اعلی", "تا نمایشِ صرف"], y=140, size=32, line_height=44)
    items = [
        (LIME, "اعلی", "نروژ، کاستاریکا، دانمارک"),
        (TEAL, "کارآمد", "هند، آفریقای جنوبی"),
        (AMBER, "نیمه‌رقابتی", "روسیه، ترکیه، مجارستان"),
        (RED, "نمایشی", "کره‌ی شمالی، ترکمنستان"),
    ]
    body += spectrum_row(90, 320, IW-180, 300, items)
    body += callout(90, 660, IW-180, 150, "این دسته‌ها مرزهای گسسته نیستند، بلکه نقاطی نمایه بر یک پیوستارِ واحدند", color=GOLD, size=22)
    body += footer_page(9, TOTAL)
    return body


def a10():
    body = base_bg()
    body += top_badge(SERIES, 10, TOTAL)
    body += icon("book", IW/2, 260, r=85, color=TEAL)
    body += title_block(["کتاب را کامل بخوانید"], y=400, size=44)
    body += rcard(90, 460, IW-180, 210)
    dl, _ = wrapped_text(IW/2, 520, "نهادِ انتخابات در جمهوری اسلامی ایران — تحلیلی نهادی، تاریخی و تطبیقی، همراه با مدلِ اختصاصیِ FTIEQM", size=23, color="rgba(255,255,255,0.85)", max_chars=26, line_height=36)
    body += dl
    bw, bh = 480, 90
    bx, by = (IW-bw)/2, 720
    body += f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="{bh/2}" fill="{TEAL}"/>\n'
    body += text(IW/2, by+bh/2+11, "برای دریافتِ کتاب پیام دهید", size=24, color=INK, weight=800)
    body += text(IW/2, 880, "نویسنده: مهدی سالم", size=20, color="rgba(255,255,255,0.65)")
    body += footer_page(10, TOTAL)
    return body


SLIDE_FUNCS = [a01, a02, a03, a04, a05, a06, a07, a08, a09, a10]
SLUGS = ["cover", "contrast-formal-real", "three-pillars", "voter-independence", "voter-shared-fate",
         "voter-awareness", "seven-link-chain", "bounded-rationality", "typology-spectrum", "cta"]
