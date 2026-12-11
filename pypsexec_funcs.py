"""مولّد تلقائياً — مكتبة pypsexec لـ APL.

مكتبة pypsexec للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pypsexec، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYPSEXEC_FUNCS = {
    "بيبسيكسيك_بيب_اوتبوت_بيب": "pypsexec.pipe.OutputPipe",
    "بيبسيكسيك_بيب_اوتبوت_بيب_بايتات": "pypsexec.pipe.OutputPipeBytes",
    "بيبسيكسيك_بيب_اوتبوت_بيب_بايتات_جلب_اوتبوت": "pypsexec.pipe.OutputPipeBytes.get_output",
    "بيبسيكسيك_بيب_اوتبوت_بيب_بايتات_هاندل_اوتبوت": "pypsexec.pipe.OutputPipeBytes.handle_output",
    "بيبسيكسيك_بيب_اوتبوت_بيب_جلب_اوتبوت": "pypsexec.pipe.OutputPipe.get_output",
    "بيبسيكسيك_بيب_اوتبوت_بيب_هاندل_اوتبوت": "pypsexec.pipe.OutputPipe.handle_output",
    "بيبسيكسيك_كلينت_كلينت": "pypsexec.client.Client",
    "بيبسيكسيك_كلينت_كلينت_إنشاء_سيرفيك": "pypsexec.client.Client.create_service",
    "بيبسيكسيك_كلينت_كلينت_احذف_سيرفيك": "pypsexec.client.Client.remove_service",
    "بيبسيكسيك_كلينت_كلينت_ديسكونيكت": "pypsexec.client.Client.disconnect",
    "بيبسيكسيك_كلينت_كلينت_شغّل_يكسيكوتابل": "pypsexec.client.Client.run_executable",
    "بيبسيكسيك_كلينت_كلينت_كلينوب": "pypsexec.client.Client.cleanup",
    "بيبسيكسيك_كلينت_كلينت_كونيكت": "pypsexec.client.Client.connect",
    "بيبسيكسيك_يكسيبتيونس_PA_يكسيك_استثناء": "pypsexec.exceptions.PAExecException",
    "بيبسيكسيك_يكسيبتيونس_PDU_استثناء": "pypsexec.exceptions.PDUException",
    "بيبسيكسيك_يكسيبتيونس_SCMR_استثناء": "pypsexec.exceptions.SCMRException",
    "بيبسيكسيك_يكسيبتيونس_بيبسيكسيك_استثناء": "pypsexec.exceptions.PypsexecException",
}

PYPSEXEC_CONSTS = {
}

IMPORT_MODULES = ['pypsexec', 'pypsexec.client', 'pypsexec.exceptions', 'pypsexec.pipe']
IMPORT_CHECK = r"(?<![\w.])(?:pypsexec)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYPSEXEC_HELP = [
    "# pypsexec - مكتبة pypsexec للغة APL",
]

_PYPSEXEC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pypsexec_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYPSEXEC_CONSTS:
        return PYPSEXEC_CONSTS[word]
    if word in PYPSEXEC_FUNCS:
        return PYPSEXEC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYPSEXEC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYPSEXEC_TOKEN.sub(_pypsexec_replace, text)
