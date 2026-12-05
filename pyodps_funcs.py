"""مولّد تلقائياً — مكتبة pyodps لـ APL.

مكتبة benchmarks للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية benchmarks، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYODPS_FUNCS = {
    "بينتشماركس_بيرف_أنواع_تيست_ضبط_ريكورد_فيلد_اري": "benchmarks.perf_types.test_set_record_field_array",
    "بينتشماركس_بيرف_أنواع_تيست_ضبط_ريكورد_فيلد_بولين": "benchmarks.perf_types.test_set_record_field_boolean",
    "بينتشماركس_بيرف_أنواع_تيست_ضبط_ريكورد_فيلد_بيجينت": "benchmarks.perf_types.test_set_record_field_bigint",
    "بينتشماركس_بيرف_أنواع_تيست_ضبط_ريكورد_فيلد_تاريخ_ووقت": "benchmarks.perf_types.test_set_record_field_datetime",
    "بينتشماركس_بيرف_أنواع_تيست_ضبط_ريكورد_فيلد_داوبل": "benchmarks.perf_types.test_set_record_field_double",
    "بينتشماركس_بيرف_أنواع_تيست_ضبط_ريكورد_فيلد_ديسيمال": "benchmarks.perf_types.test_set_record_field_decimal",
    "بينتشماركس_بيرف_أنواع_تيست_ضبط_ريكورد_فيلد_ستروكت": "benchmarks.perf_types.test_set_record_field_struct",
    "بينتشماركس_بيرف_أنواع_تيست_ضبط_ريكورد_فيلد_طبّق": "benchmarks.perf_types.test_set_record_field_map",
    "بينتشماركس_بيرف_أنواع_تيست_ضبط_ريكورد_فيلد_نص": "benchmarks.perf_types.test_set_record_field_string",
    "بينتشماركس_بينتشماركس_وقت_فورمات": "benchmarks.benchmarks.TimeFormat",
    "بينتشماركس_بينتشماركس_وقت_فورمات_سيتوب": "benchmarks.benchmarks.TimeFormat.setup",
    "بينتشماركس_بينتشماركس_وقت_فورمات_وقت_فورمات_بار": "benchmarks.benchmarks.TimeFormat.time_format_bar",
    "بينتشماركس_بينتشماركس_وقت_فورمات_وقت_فورمات_ستاتوس_بار": "benchmarks.benchmarks.TimeFormat.time_format_status_bar",
    "بينتشماركس_بينتشماركس_وقت_فورمات_وقت_فورمات_كاونتير": "benchmarks.benchmarks.TimeFormat.time_format_counter",
}

PYODPS_CONSTS = {
    "بينتشماركس_بيرف_أنواع_DATA_اماونت": "benchmarks.perf_types.DATA_AMOUNT",
    "بينتشماركس_بيرف_أنواع_بوفير_SIZE": "benchmarks.perf_types.BUFFER_SIZE",
    "بينتشماركس_بيرف_أنواع_كومبريس_DATA": "benchmarks.perf_types.COMPRESS_DATA",
    "بينتشماركس_بيرف_أنواع_نص_ليتيرال": "benchmarks.perf_types.STRING_LITERAL",
}

IMPORT_MODULES = ['benchmarks', 'benchmarks.benchmarks', 'benchmarks.perf_types']
IMPORT_CHECK = r"(?<![\w.])(?:benchmarks)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYODPS_HELP = [
    "# pyodps - مكتبة benchmarks للغة APL",
]

_PYODPS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyodps_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYODPS_CONSTS:
        return PYODPS_CONSTS[word]
    if word in PYODPS_FUNCS:
        return PYODPS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYODPS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYODPS_TOKEN.sub(_pyodps_replace, text)
