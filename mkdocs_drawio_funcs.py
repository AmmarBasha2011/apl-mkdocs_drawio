"""مولّد تلقائياً — مكتبة mkdocs_drawio لـ APL.

مكتبة mkdocs_drawio للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mkdocs_drawio، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MKDOCS_DRAWIO_FUNCS = {
    "مكدوكس_دراويو_بلوجين_تولبار": "mkdocs_drawio.plugin.Toolbar",
    "مكدوكس_دراويو_بلوجين_دراويو_إعداد": "mkdocs_drawio.plugin.DrawioConfig",
    "مكدوكس_دراويو_بلوجين_دراويو_بلوجين": "mkdocs_drawio.plugin.DrawioPlugin",
    "مكدوكس_دراويو_بلوجين_دراويو_بلوجين_بارس_دياجرام": "mkdocs_drawio.plugin.DrawioPlugin.parse_diagram",
    "مكدوكس_دراويو_بلوجين_دراويو_بلوجين_جلب_تولبار_إعداد": "mkdocs_drawio.plugin.DrawioPlugin.get_toolbar_config",
    "مكدوكس_دراويو_بلوجين_دراويو_بلوجين_جلب_دياجرام_إعداد": "mkdocs_drawio.plugin.DrawioPlugin.get_diagram_config",
    "مكدوكس_دراويو_بلوجين_دراويو_بلوجين_ريتريف_مكسفيل": "mkdocs_drawio.plugin.DrawioPlugin.retrieve_mxfile",
    "مكدوكس_دراويو_بلوجين_دراويو_بلوجين_ريندير_دراويو_دياجرامس": "mkdocs_drawio.plugin.DrawioPlugin.render_drawio_diagrams",
    "مكدوكس_دراويو_بلوجين_دراويو_بلوجين_سوبستيتوت_ويث_ملف": "mkdocs_drawio.plugin.DrawioPlugin.substitute_with_file",
    "مكدوكس_دراويو_بلوجين_دراويو_بلوجين_سوبستيتوت_ويث_ورل": "mkdocs_drawio.plugin.DrawioPlugin.substitute_with_url",
    "مكدوكس_دراويو_بلوجين_دراويو_بلوجين_عند_إعداد": "mkdocs_drawio.plugin.DrawioPlugin.on_config",
    "مكدوكس_دراويو_بلوجين_دراويو_بلوجين_عند_بوست_باج": "mkdocs_drawio.plugin.DrawioPlugin.on_post_page",
    "مكدوكس_دراويو_بلوجين_دراويو_بلوجين_عند_بوست_بويلد": "mkdocs_drawio.plugin.DrawioPlugin.on_post_build",
}

MKDOCS_DRAWIO_CONSTS = {
}

IMPORT_MODULES = ['mkdocs_drawio', 'mkdocs_drawio.plugin']
IMPORT_CHECK = r"(?<![\w.])(?:mkdocs_drawio)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MKDOCS_DRAWIO_HELP = [
    "# mkdocs_drawio - مكتبة mkdocs_drawio للغة APL",
]

_MKDOCS_DRAWIO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mkdocs_drawio_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MKDOCS_DRAWIO_CONSTS:
        return MKDOCS_DRAWIO_CONSTS[word]
    if word in MKDOCS_DRAWIO_FUNCS:
        return MKDOCS_DRAWIO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MKDOCS_DRAWIO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MKDOCS_DRAWIO_TOKEN.sub(_mkdocs_drawio_replace, text)
