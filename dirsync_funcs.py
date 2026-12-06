"""مولّد تلقائياً — مكتبة dirsync لـ APL.

مكتبة dirsync للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dirsync، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DIRSYNC_FUNCS = {
    "ديرسينك_خيارات_ارج_بارسير": "dirsync.options.ArgParser",
    "ديرسينك_خيارات_ارج_بارسير_بارس_ارجس": "dirsync.options.ArgParser.parse_args",
    "ديرسينك_خيارات_ارج_بارسير_حمّل_كفج": "dirsync.options.ArgParser.load_cfg",
    "ديرسينك_سينسير_DCMP": "dirsync.syncer.DCMP",
    "ديرسينك_سينسير_سينسير": "dirsync.syncer.Syncer",
    "ديرسينك_سينسير_سينسير_تزامن": "dirsync.syncer.Syncer.sync",
    "ديرسينك_سينسير_سينسير_حدّث": "dirsync.syncer.Syncer.update",
    "ديرسينك_سينسير_سينسير_دو_ورك": "dirsync.syncer.Syncer.do_work",
    "ديرسينك_سينسير_سينسير_ديف": "dirsync.syncer.Syncer.diff",
    "ديرسينك_سينسير_سينسير_ريبورت": "dirsync.syncer.Syncer.report",
    "ديرسينك_سينسير_سينسير_سجل": "dirsync.syncer.Syncer.log",
    "ديرسينك_شغّل_تزامن": "dirsync.run.sync",
    "ديرسينك_شغّل_فروم_كمدلين": "dirsync.run.from_cmdline",
    "ديرسينك_فيرسيون_جلب_جيت_تشجسيت": "dirsync.version.get_git_chgset",
    "ديرسينك_فيرسيون_جلب_فيرسيون": "dirsync.version.get_version",
}

DIRSYNC_CONSTS = {
    "ديرسينك_خيارات_USER_CFG_FILE": "dirsync.options.USER_CFG_FILE",
    "ديرسينك_خيارات_افتراضي_USER_CFG": "dirsync.options.DEFAULT_USER_CFG",
}

IMPORT_MODULES = ['dirsync', 'dirsync.options', 'dirsync.run', 'dirsync.syncer', 'dirsync.version']
IMPORT_CHECK = r"(?<![\w.])(?:dirsync)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DIRSYNC_HELP = [
    "# dirsync - مكتبة dirsync للغة APL",
]

_DIRSYNC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dirsync_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DIRSYNC_CONSTS:
        return DIRSYNC_CONSTS[word]
    if word in DIRSYNC_FUNCS:
        return DIRSYNC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DIRSYNC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DIRSYNC_TOKEN.sub(_dirsync_replace, text)
