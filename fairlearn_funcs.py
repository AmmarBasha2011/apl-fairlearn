"""مولّد تلقائياً — مكتبة fairlearn لـ APL.

العدالة في تعلم الآلة.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fairlearn، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FAIRLEARN_FUNCS = {
    "عدالة_ريدوكتيونس_ابسولوت_لوس": "fairlearn.reductions.AbsoluteLoss",
    "عدالة_ريدوكتيونس_ابسولوت_لوس_يفال": "fairlearn.reductions.AbsoluteLoss.eval",
    "عدالة_ريدوكتيونس_كلاسيفيكاتيون_مومينت": "fairlearn.reductions.ClassificationMoment",
    "عدالة_ريدوكتيونس_لوس_مومينت": "fairlearn.reductions.LossMoment",
    "عدالة_ريدوكتيونس_متوسط_لوس": "fairlearn.reductions.MeanLoss",
    "عدالة_ريدوكتيونس_مومينت": "fairlearn.reductions.Moment",
    "عدالة_ريدوكتيونس_مومينت_افتراضي_وبجيكتيف": "fairlearn.reductions.Moment.default_objective",
    "عدالة_ريدوكتيونس_مومينت_باوند": "fairlearn.reductions.Moment.bound",
    "عدالة_ريدوكتيونس_مومينت_بروجيكت_لامبدا": "fairlearn.reductions.Moment.project_lambda",
    "عدالة_ريدوكتيونس_مومينت_جاما": "fairlearn.reductions.Moment.gamma",
    "عدالة_ريدوكتيونس_مومينت_حمّل_بيانات": "fairlearn.reductions.Moment.load_data",
    "عدالة_ريدوكتيونس_مومينت_سيجنيد_ويغتس": "fairlearn.reductions.Moment.signed_weights",
    "عدالة_ريدوكتيونس_وتيليتي_باريتي": "fairlearn.reductions.UtilityParity",
    "عدالة_ريدوكتيونس_وتيليتي_باريتي_افتراضي_وبجيكتيف": "fairlearn.reductions.UtilityParity.default_objective",
    "عدالة_ريدوكتيونس_وتيليتي_باريتي_باوند": "fairlearn.reductions.UtilityParity.bound",
    "عدالة_ريدوكتيونس_وتيليتي_باريتي_بروجيكت_لامبدا": "fairlearn.reductions.UtilityParity.project_lambda",
    "عدالة_ريدوكتيونس_وتيليتي_باريتي_جاما": "fairlearn.reductions.UtilityParity.gamma",
    "عدالة_ريدوكتيونس_وتيليتي_باريتي_حمّل_بيانات": "fairlearn.reductions.UtilityParity.load_data",
    "عدالة_ريدوكتيونس_وتيليتي_باريتي_سيجنيد_ويغتس": "fairlearn.reductions.UtilityParity.signed_weights",
    "عدالة_شو_فيرسيونس_شو_فيرسيونس": "fairlearn.show_versions.show_versions",
    "عدالة_يكسيبتيونس_بيانات_فيرنيس_وارنينج": "fairlearn.exceptions.DataFairnessWarning",
}

FAIRLEARN_CONSTS = {
}

IMPORT_MODULES = ['fairlearn', 'fairlearn.exceptions', 'fairlearn.reductions', 'fairlearn.show_versions']
IMPORT_CHECK = r"(?<![\w.])(?:fairlearn)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FAIRLEARN_HELP = [
    "# fairlearn - العدالة في تعلم الآلة",
]

_FAIRLEARN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fairlearn_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FAIRLEARN_CONSTS:
        return FAIRLEARN_CONSTS[word]
    if word in FAIRLEARN_FUNCS:
        return FAIRLEARN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FAIRLEARN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FAIRLEARN_TOKEN.sub(_fairlearn_replace, text)
