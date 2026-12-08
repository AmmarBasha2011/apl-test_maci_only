"""مولّد تلقائياً — مكتبة test_maci_only لـ APL.

مكتبة maci للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية maci، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TEST_MACI_ONLY_FUNCS = {
    "ماسي_بيانات_ماسي_بيانات_وبج": "maci.data.MaciDataObj",
    "ماسي_خطأ_إنشاء_ملف_هاش": "maci.error.CreateFileHash",
    "ماسي_خطأ_إنشاء_هاش": "maci.error.CreateHash",
    "ماسي_خطأ_جينيرال_خطأ": "maci.error.GeneralError",
    "ماسي_خطأ_حمّل": "maci.error.Load",
    "ماسي_خطأ_حمّل_اترس": "maci.error.LoadAttrs",
    "ماسي_خطأ_حمّل_راو": "maci.error.LoadRaw",
    "ماسي_خطأ_حمّل_قاموس": "maci.error.LoadDict",
    "ماسي_خطأ_حمّل_نص": "maci.error.LoadStr",
    "ماسي_خطأ_حمّل_نص_قاموس": "maci.error.LoadStrDict",
    "ماسي_خطأ_فرّغ": "maci.error.Dump",
    "ماسي_خطأ_فرّغ_راو": "maci.error.DumpRaw",
    "ماسي_خطأ_فرّغ_نص": "maci.error.DumpStr",
    "ماسي_خطأ_كلين_فورمات": "maci.error.CleanFormat",
    "ماسي_خطأ_كومبار_ملف_هاش": "maci.error.CompareFileHash",
    "ماسي_خطأ_ماسي_خطأ": "maci.error.MaciError",
    "ماسي_خطأ_هينت": "maci.error.Hint",
}

TEST_MACI_ONLY_CONSTS = {
}

IMPORT_MODULES = ['maci', 'maci.data', 'maci.error']
IMPORT_CHECK = r"(?<![\w.])(?:maci)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TEST_MACI_ONLY_HELP = [
    "# test_maci_only - مكتبة maci للغة APL",
]

_TEST_MACI_ONLY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _test_maci_only_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TEST_MACI_ONLY_CONSTS:
        return TEST_MACI_ONLY_CONSTS[word]
    if word in TEST_MACI_ONLY_FUNCS:
        return TEST_MACI_ONLY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TEST_MACI_ONLY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TEST_MACI_ONLY_TOKEN.sub(_test_maci_only_replace, text)
