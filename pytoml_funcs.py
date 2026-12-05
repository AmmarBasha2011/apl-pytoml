"""مولّد تلقائياً — مكتبة pytoml لـ APL.

مكتبة pytoml للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytoml، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTOML_FUNCS = {
    "بيتومل_بارسير_حمّل": "pytoml.parser.load",
    "بيتومل_بارسير_لودس": "pytoml.parser.loads",
    "بيتومل_كور_تومل_خطأ": "pytoml.core.TomlError",
    "بيتومل_وتيلس_بارس_رفك_3339": "pytoml.utils.parse_rfc3339",
    "بيتومل_وتيلس_بارس_رفك_3339_ري": "pytoml.utils.parse_rfc3339_re",
    "بيتومل_وتيلس_فورمات_رفك_3339": "pytoml.utils.format_rfc3339",
    "بيتومل_وريتير_دومبس": "pytoml.writer.dumps",
    "بيتومل_وريتير_فرّغ": "pytoml.writer.dump",
}

PYTOML_CONSTS = {
}

IMPORT_MODULES = ['pytoml', 'pytoml.core', 'pytoml.parser', 'pytoml.utils', 'pytoml.writer']
IMPORT_CHECK = r"(?<![\w.])(?:pytoml)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTOML_HELP = [
    "# pytoml - مكتبة pytoml للغة APL",
]

_PYTOML_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytoml_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTOML_CONSTS:
        return PYTOML_CONSTS[word]
    if word in PYTOML_FUNCS:
        return PYTOML_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTOML_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTOML_TOKEN.sub(_pytoml_replace, text)
