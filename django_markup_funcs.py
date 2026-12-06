"""مولّد تلقائياً — مكتبة django_markup لـ APL.

مكتبة django_markup للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية django_markup، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_MARKUP_FUNCS = {
    "دجانجو_ماركوب_صفّي_تيكستيل_صفّي_تيكستيل_ماركوب_صفّي": "django_markup.filter.textile_filter.TextileMarkupFilter",
    "دجانجو_ماركوب_صفّي_تيكستيل_صفّي_تيكستيل_ماركوب_صفّي_ريندير": "django_markup.filter.textile_filter.TextileMarkupFilter.render",
    "دجانجو_ماركوب_صفّي_رست_صفّي_رست_ماركوب_صفّي": "django_markup.filter.rst_filter.RstMarkupFilter",
    "دجانجو_ماركوب_صفّي_رست_صفّي_رست_ماركوب_صفّي_ريندير": "django_markup.filter.rst_filter.RstMarkupFilter.render",
    "دجانجو_ماركوب_صفّي_سمارتيبانتس_صفّي_سمارتي_بانتس_ماركوب_صفّي": "django_markup.filter.smartypants_filter.SmartyPantsMarkupFilter",
    "دجانجو_ماركوب_صفّي_سمارتيبانتس_صفّي_سمارتي_بانتس_ماركوب_صفّي_ريندير": "django_markup.filter.smartypants_filter.SmartyPantsMarkupFilter.render",
    "دجانجو_ماركوب_صفّي_لاشيء_صفّي_لاشيء_ماركوب_صفّي": "django_markup.filter.none_filter.NoneMarkupFilter",
    "دجانجو_ماركوب_صفّي_لينيبريكس_صفّي_لينيبريكس_ماركوب_صفّي": "django_markup.filter.linebreaks_filter.LinebreaksMarkupFilter",
    "دجانجو_ماركوب_صفّي_لينيبريكس_صفّي_لينيبريكس_ماركوب_صفّي_ريندير": "django_markup.filter.linebreaks_filter.LinebreaksMarkupFilter.render",
    "دجانجو_ماركوب_صفّي_ماركدون_صفّي_ماركدون_ماركوب_صفّي": "django_markup.filter.markdown_filter.MarkdownMarkupFilter",
    "دجانجو_ماركوب_صفّي_ماركدون_صفّي_ماركدون_ماركوب_صفّي_ريندير": "django_markup.filter.markdown_filter.MarkdownMarkupFilter.render",
    "دجانجو_ماركوب_صفّي_ماركوب_صفّي": "django_markup.filter.MarkupFilter",
    "دجانجو_ماركوب_صفّي_ماركوب_صفّي_ريندير": "django_markup.filter.MarkupFilter.render",
    "دجانجو_ماركوب_صفّي_ويدونت_صفّي_ويدونت_ماركوب_صفّي": "django_markup.filter.widont_filter.WidontMarkupFilter",
    "دجانجو_ماركوب_صفّي_ويدونت_صفّي_ويدونت_ماركوب_صفّي_ريندير": "django_markup.filter.widont_filter.WidontMarkupFilter.render",
}

DJANGO_MARKUP_CONSTS = {
}

IMPORT_MODULES = ['django_markup', 'django_markup.filter', 'django_markup.filter.linebreaks_filter', 'django_markup.filter.markdown_filter', 'django_markup.filter.none_filter', 'django_markup.filter.rst_filter', 'django_markup.filter.smartypants_filter', 'django_markup.filter.textile_filter', 'django_markup.filter.widont_filter']
IMPORT_CHECK = r"(?<![\w.])(?:django_markup)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_MARKUP_HELP = [
    "# django_markup - مكتبة django_markup للغة APL",
]

_DJANGO_MARKUP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_markup_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_MARKUP_CONSTS:
        return DJANGO_MARKUP_CONSTS[word]
    if word in DJANGO_MARKUP_FUNCS:
        return DJANGO_MARKUP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_MARKUP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_MARKUP_TOKEN.sub(_django_markup_replace, text)
