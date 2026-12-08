"""مولّد تلقائياً — مكتبة http_prober لـ APL.

مكتبة http_prober للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية http_prober، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HTTP_PROBER_FUNCS = {
    "هتب_بروبير_مودوليس_بروبير_بروبير_هتب_بروبير": "http_prober.modules.prober.prober.HttpProber",
    "هتب_بروبير_مودوليس_بروبير_بروبير_هتب_بروبير_بروبير": "http_prober.modules.prober.prober.HttpProber.prober",
    "هتب_بروبير_مودوليس_بروبير_بروبير_هتب_بروبير_شغّل": "http_prober.modules.prober.prober.HttpProber.run",
    "هتب_بروبير_مودوليس_بروبير_بروبير_هتب_بروبير_ماك_ريكويست": "http_prober.modules.prober.prober.HttpProber.make_request",
    "هتب_بروبير_مودوليس_كلي_كلي_كوماند_سطر": "http_prober.modules.cli.cli.CommandLine",
    "هتب_بروبير_مودوليس_كلي_كلي_كوماند_سطر_جلب_ارجومينتس": "http_prober.modules.cli.cli.CommandLine.get_arguments",
    "هتب_بروبير_مودوليس_كلي_كلي_كوماند_سطر_جلب_بانير": "http_prober.modules.cli.cli.CommandLine.get_banner",
    "هتب_بروبير_مودوليس_كلي_كلي_كوماند_سطر_جلب_هيلب": "http_prober.modules.cli.cli.CommandLine.get_help",
    "هتب_بروبير_مودوليس_كور_بدء": "http_prober.modules.core.start",
    "هتب_بروبير_مودوليس_كور_هتب_بروبير_كور": "http_prober.modules.core.HttpProberCore",
    "هتب_بروبير_مودوليس_كور_هتب_بروبير_كور_شغّل": "http_prober.modules.core.HttpProberCore.run",
    "هتب_بروبير_مودوليس_كور_هتب_بروبير_كور_مين": "http_prober.modules.core.HttpProberCore.main",
    "هتب_بروبير_مودوليس_وتيلس_وتيلس_اقرأ_فروم_ملف": "http_prober.modules.utils.utils.read_from_file",
    "هتب_بروبير_مودوليس_يكستيندير_يكستيندير_يكستيندير": "http_prober.modules.extender.extender.extender",
}

HTTP_PROBER_CONSTS = {
}

IMPORT_MODULES = ['http_prober', 'http_prober.modules.cli.cli', 'http_prober.modules.core', 'http_prober.modules.extender.extender', 'http_prober.modules.prober.prober', 'http_prober.modules.utils.utils']
IMPORT_CHECK = r"(?<![\w.])(?:http_prober)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HTTP_PROBER_HELP = [
    "# http_prober - مكتبة http_prober للغة APL",
]

_HTTP_PROBER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _http_prober_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HTTP_PROBER_CONSTS:
        return HTTP_PROBER_CONSTS[word]
    if word in HTTP_PROBER_FUNCS:
        return HTTP_PROBER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HTTP_PROBER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HTTP_PROBER_TOKEN.sub(_http_prober_replace, text)
