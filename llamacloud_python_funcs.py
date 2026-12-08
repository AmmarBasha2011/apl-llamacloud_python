"""مولّد تلقائياً — مكتبة llamacloud_python لـ APL.

مكتبة llamacloud للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية llamacloud، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LLAMACLOUD_PYTHON_FUNCS = {
    "لاماكلاود_لاماكلاود_API_خطأ": "llamacloud.llamacloud.APIError",
    "لاماكلاود_لاماكلاود_لاما_كلاود": "llamacloud.llamacloud.LlamaCloud",
    "لاماكلاود_لاماكلاود_لاما_كلاود_جينيرات_فيديو": "llamacloud.llamacloud.LlamaCloud.generate_video",
    "لاماكلاود_لاماكلاود_لاما_كلاود_جينيرات_يماج": "llamacloud.llamacloud.LlamaCloud.generate_image",
    "لاماكلاود_لاماكلاود_ميديا": "llamacloud.llamacloud.Media",
    "لاماكلاود_لاماكلاود_ميديا_ساف": "llamacloud.llamacloud.Media.save",
}

LLAMACLOUD_PYTHON_CONSTS = {
}

IMPORT_MODULES = ['llamacloud', 'llamacloud.llamacloud']
IMPORT_CHECK = r"(?<![\w.])(?:llamacloud)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LLAMACLOUD_PYTHON_HELP = [
    "# llamacloud_python - مكتبة llamacloud للغة APL",
]

_LLAMACLOUD_PYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _llamacloud_python_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LLAMACLOUD_PYTHON_CONSTS:
        return LLAMACLOUD_PYTHON_CONSTS[word]
    if word in LLAMACLOUD_PYTHON_FUNCS:
        return LLAMACLOUD_PYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LLAMACLOUD_PYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LLAMACLOUD_PYTHON_TOKEN.sub(_llamacloud_python_replace, text)
