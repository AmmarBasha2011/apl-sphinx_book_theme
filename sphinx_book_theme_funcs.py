"""مولّد تلقائياً — مكتبة sphinx_book_theme لـ APL.

مكتبة sphinx_book_theme للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sphinx_book_theme، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPHINX_BOOK_THEME_FUNCS = {
    "سفينكس_بوك_ثيم_أضف_ميتاداتا_إلى_باج": "sphinx_book_theme.add_metadata_to_page",
    "سفينكس_بوك_ثيم_تشيك_ديبريكاتيون_مفاتيح": "sphinx_book_theme.check_deprecation_keys",
    "سفينكس_بوك_ثيم_جلب_هتمل_ثيم_مسار": "sphinx_book_theme.get_html_theme_path",
    "سفينكس_بوك_ثيم_حدّث_تيمبلاتيس": "sphinx_book_theme.update_templates",
    "سفينكس_بوك_ثيم_حدّث_جينيرال_إعداد": "sphinx_book_theme.update_general_config",
    "سفينكس_بوك_ثيم_حدّث_نمط_ثيب_إعداد": "sphinx_book_theme.update_mode_thebe_config",
    "سفينكس_بوك_ثيم_ديريكتيفيس_مارجين": "sphinx_book_theme.directives.Margin",
    "سفينكس_بوك_ثيم_ديريكتيفيس_مارجين_شغّل": "sphinx_book_theme.directives.Margin.run",
    "سفينكس_بوك_ثيم_سيتوب": "sphinx_book_theme.setup",
    "سفينكس_بوك_ثيم_نوديس_ديبارت_سيد_نوت_نود": "sphinx_book_theme.nodes.depart_SideNoteNode",
    "سفينكس_بوك_ثيم_نوديس_سيد_نوت_نود": "sphinx_book_theme.nodes.SideNoteNode",
    "سفينكس_بوك_ثيم_نوديس_سيد_نوت_نود_أضف_نود": "sphinx_book_theme.nodes.SideNoteNode.add_node",
    "سفينكس_بوك_ثيم_نوديس_فيسيت_سيد_نوت_نود": "sphinx_book_theme.nodes.visit_SideNoteNode",
    "سفينكس_بوك_ثيم_هاش_اسيتس_فور_فيليس": "sphinx_book_theme.hash_assets_for_files",
    "سفينكس_بوك_ثيم_هاش_هتمل_اسيتس": "sphinx_book_theme.hash_html_assets",
    "سفينكس_بوك_ثيم_هيدير_بوتونس_أضف_هيدير_بوتونس": "sphinx_book_theme.header_buttons.add_header_buttons",
    "سفينكس_بوك_ثيم_هيدير_بوتونس_اس_منطقي": "sphinx_book_theme.header_buttons.as_bool",
    "سفينكس_بوك_ثيم_هيدير_بوتونس_بريب_هيدير_بوتونس": "sphinx_book_theme.header_buttons.prep_header_buttons",
    "سفينكس_بوك_ثيم_هيدير_بوتونس_جلب_ريبو_أجزاء": "sphinx_book_theme.header_buttons.get_repo_parts",
    "سفينكس_بوك_ثيم_هيدير_بوتونس_جلب_ريبو_ورل": "sphinx_book_theme.header_buttons.get_repo_url",
    "سفينكس_بوك_ثيم_هيدير_بوتونس_حدّث_ساورسينام": "sphinx_book_theme.header_buttons.update_sourcename",
    "سفينكس_بوك_ثيم_هيدير_بوتونس_حدّث_كونتيكست_ويث_ريبوسيتوري_معلومات": "sphinx_book_theme.header_buttons.update_context_with_repository_info",
    "سفينكس_بوك_ثيم_هيدير_بوتونس_ساورك_أضف_ساورك_بوتونس": "sphinx_book_theme.header_buttons.source.add_source_buttons",
    "سفينكس_بوك_ثيم_هيدير_بوتونس_لاونتش_أضف_لاونتش_بوتونس": "sphinx_book_theme.header_buttons.launch.add_launch_buttons",
}

SPHINX_BOOK_THEME_CONSTS = {
    "سفينكس_بوك_ثيم_افتراضي_LOG_TYPE": "sphinx_book_theme.DEFAULT_LOG_TYPE",
    "سفينكس_بوك_ثيم_ميساج_كاتالوج_NAME": "sphinx_book_theme.MESSAGE_CATALOG_NAME",
    "سفينكس_بوك_ثيم_هيدير_بوتونس_ساورك_ميساج_كاتالوج_NAME": "sphinx_book_theme.header_buttons.source.MESSAGE_CATALOG_NAME",
    "سفينكس_بوك_ثيم_هيدير_بوتونس_لاونتش_ميساج_كاتالوج_NAME": "sphinx_book_theme.header_buttons.launch.MESSAGE_CATALOG_NAME",
    "سفينكس_بوك_ثيم_هيدير_بوتونس_ميساج_كاتالوج_NAME": "sphinx_book_theme.header_buttons.MESSAGE_CATALOG_NAME",
}

IMPORT_MODULES = ['sphinx_book_theme', 'sphinx_book_theme.directives', 'sphinx_book_theme.header_buttons', 'sphinx_book_theme.header_buttons.launch', 'sphinx_book_theme.header_buttons.source', 'sphinx_book_theme.nodes']
IMPORT_CHECK = r"(?<![\w.])(?:sphinx_book_theme)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPHINX_BOOK_THEME_HELP = [
    "# sphinx_book_theme - مكتبة sphinx_book_theme للغة APL",
]

_SPHINX_BOOK_THEME_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sphinx_book_theme_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPHINX_BOOK_THEME_CONSTS:
        return SPHINX_BOOK_THEME_CONSTS[word]
    if word in SPHINX_BOOK_THEME_FUNCS:
        return SPHINX_BOOK_THEME_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPHINX_BOOK_THEME_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPHINX_BOOK_THEME_TOKEN.sub(_sphinx_book_theme_replace, text)
