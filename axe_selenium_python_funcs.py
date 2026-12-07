"""مولّد تلقائياً — مكتبة axe_selenium_python لـ APL.

مكتبة axe_selenium_python للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية axe_selenium_python، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AXE_SELENIUM_PYTHON_FUNCS = {
    "اكس_سيلينيوم_بيثون_اكس_اكس": "axe_selenium_python.axe.Axe",
    "اكس_سيلينيوم_بيثون_اكس_اكس_اكتب_ريسولتس": "axe_selenium_python.axe.Axe.write_results",
    "اكس_سيلينيوم_بيثون_اكس_اكس_ريبورت": "axe_selenium_python.axe.Axe.report",
    "اكس_سيلينيوم_بيثون_اكس_اكس_شغّل": "axe_selenium_python.axe.Axe.run",
    "اكس_سيلينيوم_بيثون_اكس_اكس_ينجيكت": "axe_selenium_python.axe.Axe.inject",
}

AXE_SELENIUM_PYTHON_CONSTS = {
}

IMPORT_MODULES = ['axe_selenium_python', 'axe_selenium_python.axe']
IMPORT_CHECK = r"(?<![\w.])(?:axe_selenium_python)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AXE_SELENIUM_PYTHON_HELP = [
    "# axe_selenium_python - مكتبة axe_selenium_python للغة APL",
]

_AXE_SELENIUM_PYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _axe_selenium_python_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AXE_SELENIUM_PYTHON_CONSTS:
        return AXE_SELENIUM_PYTHON_CONSTS[word]
    if word in AXE_SELENIUM_PYTHON_FUNCS:
        return AXE_SELENIUM_PYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AXE_SELENIUM_PYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AXE_SELENIUM_PYTHON_TOKEN.sub(_axe_selenium_python_replace, text)
