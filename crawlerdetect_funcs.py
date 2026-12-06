"""مولّد تلقائياً — مكتبة crawlerdetect لـ APL.

مكتبة crawlerdetect للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية crawlerdetect، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CRAWLERDETECT_FUNCS = {
    "كراوليرديتيكت_كراوليرديتيكت_كراولير_ديتيكت": "crawlerdetect.crawlerdetect.CrawlerDetect",
    "كراوليرديتيكت_كراوليرديتيكت_كراولير_ديتيكت_جلب_مطابقات": "crawlerdetect.crawlerdetect.CrawlerDetect.getMatches",
    "كراوليرديتيكت_كراوليرديتيكت_كراولير_ديتيكت_جلب_مطابقات_2": "crawlerdetect.crawlerdetect.CrawlerDetect.get_matches",
    "كراوليرديتيكت_كراوليرديتيكت_كراولير_ديتيكت_جلب_وا_هتب_هيديرس": "crawlerdetect.crawlerdetect.CrawlerDetect.getUaHttpHeaders",
    "كراوليرديتيكت_كراوليرديتيكت_كراولير_ديتيكت_جلب_وا_هتب_هيديرس_2": "crawlerdetect.crawlerdetect.CrawlerDetect.get_ua_http_headers",
    "كراوليرديتيكت_كراوليرديتيكت_كراولير_ديتيكت_ضبط_هتب_هيديرس": "crawlerdetect.crawlerdetect.CrawlerDetect.setHttpHeaders",
    "كراوليرديتيكت_كراوليرديتيكت_كراولير_ديتيكت_ضبط_هتب_هيديرس_2": "crawlerdetect.crawlerdetect.CrawlerDetect.set_http_headers",
    "كراوليرديتيكت_كراوليرديتيكت_كراولير_ديتيكت_ضبط_وسير_اجينت": "crawlerdetect.crawlerdetect.CrawlerDetect.setUserAgent",
    "كراوليرديتيكت_كراوليرديتيكت_كراولير_ديتيكت_ضبط_وسير_اجينت_2": "crawlerdetect.crawlerdetect.CrawlerDetect.set_user_agent",
    "كراوليرديتيكت_كراوليرديتيكت_كراولير_ديتيكت_هل_كراولير": "crawlerdetect.crawlerdetect.CrawlerDetect.isCrawler",
    "كراوليرديتيكت_كراوليرديتيكت_كراولير_ديتيكت_هل_كراولير_2": "crawlerdetect.crawlerdetect.CrawlerDetect.is_crawler",
    "كراوليرديتيكت_كلي_مين": "crawlerdetect.cli.main",
}

CRAWLERDETECT_CONSTS = {
    "كراوليرديتيكت_كراوليرديتيكت_كراولير_ديتيكت_CACHE_SIZE": "crawlerdetect.crawlerdetect.CrawlerDetect.CACHE_SIZE",
}

IMPORT_MODULES = ['crawlerdetect', 'crawlerdetect.cli', 'crawlerdetect.crawlerdetect']
IMPORT_CHECK = r"(?<![\w.])(?:crawlerdetect)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CRAWLERDETECT_HELP = [
    "# crawlerdetect - مكتبة crawlerdetect للغة APL",
]

_CRAWLERDETECT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _crawlerdetect_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CRAWLERDETECT_CONSTS:
        return CRAWLERDETECT_CONSTS[word]
    if word in CRAWLERDETECT_FUNCS:
        return CRAWLERDETECT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CRAWLERDETECT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CRAWLERDETECT_TOKEN.sub(_crawlerdetect_replace, text)
