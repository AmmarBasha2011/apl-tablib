"""مولّد تلقائياً — مكتبة tablib لـ APL.

مكتبة tablib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tablib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TABLIB_FUNCS = {
    "تابليب_فورماتس_حمّل_فورمات_كلاس": "tablib.formats.load_format_class",
    "تابليب_فورماتس_ريجيستري": "tablib.formats.Registry",
    "تابليب_فورماتس_ريجيستري_جلب_فورمات": "tablib.formats.Registry.get_format",
    "تابليب_فورماتس_ريجيستري_ريجيستير": "tablib.formats.Registry.register",
    "تابليب_فورماتس_ريجيستري_ريجيستير_بويلتينس": "tablib.formats.Registry.register_builtins",
    "تابليب_فورماتس_ريجيستري_فورماتس": "tablib.formats.Registry.formats",
    "تابليب_فورماتس_فورمات_ديسكريبتور_أساس": "tablib.formats.FormatDescriptorBase",
    "تابليب_فورماتس_فورمات_ديسكريبتور_أساس_ينسور_فورمات_لوديد": "tablib.formats.FormatDescriptorBase.ensure_format_loaded",
    "تابليب_فورماتس_يمبورت_يكسبورت_بوك_ديسكريبتور": "tablib.formats.ImportExportBookDescriptor",
    "تابليب_فورماتس_يمبورت_يكسبورت_ضبط_ديسكريبتور": "tablib.formats.ImportExportSetDescriptor",
    "تابليب_كور_داتابوك": "tablib.core.Databook",
    "تابليب_كور_داتابوك_أضف_شيت": "tablib.core.Databook.add_sheet",
    "تابليب_كور_داتابوك_حمّل": "tablib.core.Databook.load",
    "تابليب_كور_داتابوك_شيتس": "tablib.core.Databook.sheets",
    "تابليب_كور_داتابوك_ويب": "tablib.core.Databook.wipe",
    "تابليب_كور_داتابوك_يكسبورت": "tablib.core.Databook.export",
    "تابليب_كور_داتاسيت": "tablib.core.Dataset",
    "تابليب_كور_داتاسيت_أدرج": "tablib.core.Dataset.insert",
    "تابليب_كور_داتاسيت_أدرج_سيباراتور": "tablib.core.Dataset.insert_separator",
    "تابليب_كور_داتاسيت_أدرج_كول": "tablib.core.Dataset.insert_col",
    "تابليب_كور_داتاسيت_أضف_فورماتير": "tablib.core.Dataset.add_formatter",
    "تابليب_كور_داتاسيت_ألحق": "tablib.core.Dataset.append",
    "تابليب_كور_داتاسيت_ألحق_سيباراتور": "tablib.core.Dataset.append_separator",
    "تابليب_كور_داتاسيت_ألحق_كول": "tablib.core.Dataset.append_col",
    "تابليب_كور_داتاسيت_احذف_دوبليكاتيس": "tablib.core.Dataset.remove_duplicates",
    "تابليب_كور_داتاسيت_اسحب": "tablib.core.Dataset.pop",
    "تابليب_كور_داتاسيت_بدّل": "tablib.core.Dataset.transpose",
    "تابليب_كور_داتاسيت_جلب": "tablib.core.Dataset.get",
    "تابليب_كور_داتاسيت_جلب_تسف": "tablib.core.Dataset.get_tsv",
    "تابليب_كور_داتاسيت_جلب_جسون": "tablib.core.Dataset.get_json",
    "تابليب_كور_داتاسيت_جلب_جيرا": "tablib.core.Dataset.get_jira",
    "تابليب_كور_داتاسيت_جلب_دبف": "tablib.core.Dataset.get_dbf",
    "تابليب_كور_داتاسيت_جلب_دف": "tablib.core.Dataset.get_df",
    "تابليب_كور_داتاسيت_جلب_رست": "tablib.core.Dataset.get_rst",
    "تابليب_كور_داتاسيت_جلب_سقل": "tablib.core.Dataset.get_sql",
    "تابليب_كور_داتاسيت_جلب_كسف": "tablib.core.Dataset.get_csv",
    "تابليب_كور_داتاسيت_جلب_كسلس": "tablib.core.Dataset.get_xls",
    "تابليب_كور_داتاسيت_جلب_كسلسكس": "tablib.core.Dataset.get_xlsx",
    "تابليب_كور_داتاسيت_جلب_كلي": "tablib.core.Dataset.get_cli",
    "تابليب_كور_داتاسيت_جلب_كول": "tablib.core.Dataset.get_col",
    "تابليب_كور_داتاسيت_جلب_لاتيكس": "tablib.core.Dataset.get_latex",
    "تابليب_كور_داتاسيت_جلب_هتمل": "tablib.core.Dataset.get_html",
    "تابليب_كور_داتاسيت_جلب_ودس": "tablib.core.Dataset.get_ods",
    "تابليب_كور_داتاسيت_جلب_يامل": "tablib.core.Dataset.get_yaml",
    "تابليب_كور_داتاسيت_حمّل": "tablib.core.Dataset.load",
    "تابليب_كور_داتاسيت_ربوب": "tablib.core.Dataset.rpop",
    "تابليب_كور_داتاسيت_ربوش": "tablib.core.Dataset.rpush",
    "تابليب_كور_داتاسيت_ربوش_كول": "tablib.core.Dataset.rpush_col",
    "تابليب_كور_داتاسيت_رتّب": "tablib.core.Dataset.sort",
    "تابليب_كور_داتاسيت_ستاك": "tablib.core.Dataset.stack",
    "تابليب_كور_داتاسيت_ستاك_كولس": "tablib.core.Dataset.stack_cols",
    "تابليب_كور_داتاسيت_سوبسيت": "tablib.core.Dataset.subset",
    "تابليب_كور_داتاسيت_صفّي": "tablib.core.Dataset.filter",
    "تابليب_كور_داتاسيت_ضبط_تسف": "tablib.core.Dataset.set_tsv",
    "تابليب_كور_داتاسيت_ضبط_جسون": "tablib.core.Dataset.set_json",
    "تابليب_كور_داتاسيت_ضبط_جيرا": "tablib.core.Dataset.set_jira",
    "تابليب_كور_داتاسيت_ضبط_دبف": "tablib.core.Dataset.set_dbf",
    "تابليب_كور_داتاسيت_ضبط_دف": "tablib.core.Dataset.set_df",
    "تابليب_كور_داتاسيت_ضبط_رست": "tablib.core.Dataset.set_rst",
    "تابليب_كور_داتاسيت_ضبط_سقل": "tablib.core.Dataset.set_sql",
    "تابليب_كور_داتاسيت_ضبط_كسف": "tablib.core.Dataset.set_csv",
    "تابليب_كور_داتاسيت_ضبط_كسلس": "tablib.core.Dataset.set_xls",
    "تابليب_كور_داتاسيت_ضبط_كسلسكس": "tablib.core.Dataset.set_xlsx",
    "تابليب_كور_داتاسيت_ضبط_كلي": "tablib.core.Dataset.set_cli",
    "تابليب_كور_داتاسيت_ضبط_لاتيكس": "tablib.core.Dataset.set_latex",
    "تابليب_كور_داتاسيت_ضبط_هتمل": "tablib.core.Dataset.set_html",
    "تابليب_كور_داتاسيت_ضبط_ودس": "tablib.core.Dataset.set_ods",
    "تابليب_كور_داتاسيت_ضبط_يامل": "tablib.core.Dataset.set_yaml",
    "تابليب_كور_داتاسيت_لبوب": "tablib.core.Dataset.lpop",
    "تابليب_كور_داتاسيت_لبوش": "tablib.core.Dataset.lpush",
    "تابليب_كور_داتاسيت_لبوش_كول": "tablib.core.Dataset.lpush_col",
    "تابليب_كور_داتاسيت_مدّد": "tablib.core.Dataset.extend",
    "تابليب_كور_داتاسيت_ويب": "tablib.core.Dataset.wipe",
    "تابليب_كور_داتاسيت_يكسبورت": "tablib.core.Dataset.export",
    "تابليب_كور_ديتيكت_فورمات": "tablib.core.detect_format",
    "تابليب_كور_رو": "tablib.core.Row",
    "تابليب_كور_رو_أدرج": "tablib.core.Row.insert",
    "تابليب_كور_رو_ألحق": "tablib.core.Row.append",
    "تابليب_كور_رو_انسخ": "tablib.core.Row.copy",
    "تابليب_كور_رو_ربوش": "tablib.core.Row.rpush",
    "تابليب_كور_رو_لبوش": "tablib.core.Row.lpush",
    "تابليب_كور_رو_يملك_تاج": "tablib.core.Row.has_tag",
    "تابليب_كور_يمبورت_بوك": "tablib.core.import_book",
    "تابليب_كور_يمبورت_ضبط": "tablib.core.import_set",
    "تابليب_وتيلس_نورماليز_ينبوت": "tablib.utils.normalize_input",
    "تابليب_يكسيبتيونس_تابليب_استثناء": "tablib.exceptions.TablibException",
    "تابليب_يكسيبتيونس_هيديرس_نيديد": "tablib.exceptions.HeadersNeeded",
    "تابليب_يكسيبتيونس_ونسوبورتيد_فورمات": "tablib.exceptions.UnsupportedFormat",
    "تابليب_يكسيبتيونس_ينفاليد_داتاسيت_فهرس": "tablib.exceptions.InvalidDatasetIndex",
    "تابليب_يكسيبتيونس_ينفاليد_داتاسيت_نوع": "tablib.exceptions.InvalidDatasetType",
    "تابليب_يكسيبتيونس_ينفاليد_ديمينسيونس": "tablib.exceptions.InvalidDimensions",
}

TABLIB_CONSTS = {
}

IMPORT_MODULES = ['tablib', 'tablib.core', 'tablib.exceptions', 'tablib.formats', 'tablib.utils']
IMPORT_CHECK = r"(?<![\w.])(?:tablib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TABLIB_HELP = [
    "# tablib - مكتبة tablib للغة APL",
]

_TABLIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tablib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TABLIB_CONSTS:
        return TABLIB_CONSTS[word]
    if word in TABLIB_FUNCS:
        return TABLIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TABLIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TABLIB_TOKEN.sub(_tablib_replace, text)
