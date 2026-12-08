"""مولّد تلقائياً — مكتبة pba لـ APL.

مكتبة pba للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pba، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PBA_FUNCS = {
    "با_بوكس_بوكس": "pba.pbox.Pbox",
    "با_بوكس_بوكس_أدنى": "pba.pbox.Pbox.min",
    "با_بوكس_بوكس_أضف": "pba.pbox.Pbox.add",
    "با_بوكس_بوكس_أقصى": "pba.pbox.Pbox.max",
    "با_بوكس_بوكس_بلوت": "pba.pbox.Pbox.plot",
    "با_بوكس_بوكس_بو": "pba.pbox.Pbox.pow",
    "با_بوكس_بوكس_ترونكات": "pba.pbox.Pbox.truncate",
    "با_بوكس_بوكس_جت": "pba.pbox.Pbox.gt",
    "با_بوكس_بوكس_جلب_بروبابيليتي": "pba.pbox.Pbox.get_probability",
    "با_بوكس_بوكس_جلب_ينتيرفال": "pba.pbox.Pbox.get_interval",
    "با_بوكس_بوكس_جي": "pba.pbox.Pbox.ge",
    "با_بوكس_بوكس_ديف": "pba.pbox.Pbox.div",
    "با_بوكس_بوكس_ريسيب": "pba.pbox.Pbox.recip",
    "با_بوكس_بوكس_سترادليس": "pba.pbox.Pbox.straddles",
    "با_بوكس_بوكس_سترادليس_زيرو": "pba.pbox.Pbox.straddles_zero",
    "با_بوكس_بوكس_سقرت": "pba.pbox.Pbox.sqrt",
    "با_بوكس_بوكس_سوب": "pba.pbox.Pbox.sub",
    "با_بوكس_بوكس_سوبورت": "pba.pbox.Pbox.support",
    "با_بوكس_بوكس_سوماري": "pba.pbox.Pbox.summary",
    "با_بوكس_بوكس_شو": "pba.pbox.Pbox.show",
    "با_بوكس_بوكس_لت": "pba.pbox.Pbox.lt",
    "با_بوكس_بوكس_لو": "pba.pbox.Pbox.lo",
    "با_بوكس_بوكس_لوجيكالاند": "pba.pbox.Pbox.logicaland",
    "با_بوكس_بوكس_لوجيكالور": "pba.pbox.Pbox.logicalor",
    "با_بوكس_بوكس_لي": "pba.pbox.Pbox.le",
    "با_بوكس_بوكس_متوسط": "pba.pbox.Pbox.mean",
    "با_بوكس_بوكس_مول": "pba.pbox.Pbox.mul",
    "با_بوكس_بوكس_هي": "pba.pbox.Pbox.hi",
    "با_بوكس_بوكس_وسيط": "pba.pbox.Pbox.median",
    "با_بوكس_بوكس_وناري": "pba.pbox.Pbox.unary",
    "با_بوكس_بوكس_يكسب": "pba.pbox.Pbox.exp",
    "با_بوكس_بوكس_يمب": "pba.pbox.Pbox.imp",
    "با_بوكس_بوكس_ينتيربولات": "pba.pbox.Pbox.interpolate",
    "با_بوكس_بوكس_ينف": "pba.pbox.Pbox.env",
    "با_بوكس_ترونكات": "pba.pbox.truncate",
    "با_بوكس_تشانج_افتراضي_اريثميتيك_ميثود": "pba.pbox.change_default_arithmetic_method",
    "با_بوكس_كونستروكتورس_باراميتريك_باراميتريك": "pba.pbox_constructors.parametric.parametric",
    "با_بوكس_كونستروكتورس_باراميتريك_باراميتريك_ماك_بوكس": "pba.pbox_constructors.parametric.parametric.make_pbox",
    "با_بوكس_كونستروكتورس_ديستريبوتيونس_KM": "pba.pbox_constructors.distributions.KM",
    "با_بوكس_كونستروكتورس_ديستريبوتيونس_KN": "pba.pbox_constructors.distributions.KN",
    "با_بوكس_كونستروكتورس_ديستريبوتيونس_بيتا": "pba.pbox_constructors.distributions.beta",
    "با_بوكس_كونستروكتورس_ديستريبوتيونس_ت": "pba.pbox_constructors.distributions.t",
    "با_بوكس_كونستروكتورس_ديستريبوتيونس_ترابز": "pba.pbox_constructors.distributions.trapz",
    "با_بوكس_كونستروكتورس_ديستريبوتيونس_فولدنورم": "pba.pbox_constructors.distributions.foldnorm",
    "با_بوكس_كونستروكتورس_ديستريبوتيونس_لوجنورمال": "pba.pbox_constructors.distributions.lognormal",
    "با_بوكس_كونستروكتورس_ديستريبوتيونس_ونيفورم": "pba.pbox_constructors.distributions.uniform",
    "با_بوكس_كونستروكتورس_ديستريبوتيونس_ويبول": "pba.pbox_constructors.distributions.weibull",
    "با_بوكس_كونستروكتورس_نون_باراميتريك_ME_أدنى_أقصى_متوسط_ستد": "pba.pbox_constructors.non_parametric.ME_min_max_mean_std",
    "با_بوكس_كونستروكتورس_نون_باراميتريك_M_لنورم": "pba.pbox_constructors.non_parametric.MLnorm",
    "با_بوكس_كونستروكتورس_نون_باراميتريك_أدنى_أقصى_متوسط": "pba.pbox_constructors.non_parametric.min_max_mean",
    "با_بوكس_كونستروكتورس_نون_باراميتريك_أدنى_أقصى_متوسط_ستد": "pba.pbox_constructors.non_parametric.min_max_mean_std",
    "با_بوكس_كونستروكتورس_نون_باراميتريك_أدنى_أقصى_متوسط_فار": "pba.pbox_constructors.non_parametric.min_max_mean_var",
    "با_بوكس_كونستروكتورس_نون_باراميتريك_أدنى_أقصى_نمط": "pba.pbox_constructors.non_parametric.min_max_mode",
    "با_بوكس_كونستروكتورس_نون_باراميتريك_أدنى_أقصى_وسيط": "pba.pbox_constructors.non_parametric.min_max_median",
    "با_بوكس_كونستروكتورس_نون_باراميتريك_أدنى_أقصى_وسيط_هل_نمط": "pba.pbox_constructors.non_parametric.min_max_median_is_mode",
    "با_بوكس_كونستروكتورس_نون_باراميتريك_أدنى_متوسط": "pba.pbox_constructors.non_parametric.min_mean",
    "با_بوكس_كونستروكتورس_نون_باراميتريك_أقصى_متوسط": "pba.pbox_constructors.non_parametric.max_mean",
    "با_بوكس_كونستروكتورس_نون_باراميتريك_بوس_متوسط_ستد": "pba.pbox_constructors.non_parametric.pos_mean_std",
    "با_بوكس_كونستروكتورس_نون_باراميتريك_بوكس": "pba.pbox_constructors.non_parametric.box",
    "با_بوكس_كونستروكتورس_نون_باراميتريك_فروم_بيرسينتيليس": "pba.pbox_constructors.non_parametric.from_percentiles",
    "با_بوكس_كونستروكتورس_نون_باراميتريك_متماثل_متوسط_ستد": "pba.pbox_constructors.non_parametric.symmetric_mean_std",
    "با_بوكس_كونستروكتورس_نون_باراميتريك_متوسط_ستد": "pba.pbox_constructors.non_parametric.mean_std",
    "با_بوكس_كونستروكتورس_نون_باراميتريك_متوسط_فار": "pba.pbox_constructors.non_parametric.mean_var",
    "با_بوكس_كونستروكتورس_نون_باراميتريك_وهات_I_كنو": "pba.pbox_constructors.non_parametric.what_I_know",
    "با_بوكس_ميكستور": "pba.pbox.mixture",
    "با_بوكس_نوت_ينكريسينج_خطأ": "pba.pbox.NotIncreasingError",
    "با_بوكس_يسار_قائمة": "pba.pbox.left_list",
    "با_بوكس_يمبوسيتيون": "pba.pbox.imposition",
    "با_بوكس_يمين_قائمة": "pba.pbox.right_list",
    "با_كبوكس_سينغ": "pba.cbox.singh",
    "با_كبوكس_كبوكس": "pba.cbox.Cbox",
    "با_كبوكس_كبوكس_أضف": "pba.cbox.Cbox.add",
    "با_كبوكس_كبوكس_جلب_كونفيدينك_ينتيرفال": "pba.cbox.Cbox.get_confidence_interval",
    "با_كبوكس_كبوكس_ديف": "pba.cbox.Cbox.div",
    "با_كبوكس_كبوكس_ريسيب": "pba.cbox.Cbox.recip",
    "با_كبوكس_كبوكس_سوب": "pba.cbox.Cbox.sub",
    "با_كبوكس_كبوكس_مول": "pba.cbox.Cbox.mul",
    "با_كوبولا_F": "pba.copula.F",
    "با_كوبولا_F_جين": "pba.copula.FGen",
    "با_كوبولا_F_ينف": "pba.copula.FInv",
    "با_كوبولا_M": "pba.copula.M",
    "با_كوبولا_W": "pba.copula.W",
    "با_كوبولا_بي": "pba.copula.pi",
    "با_كوبولا_بيرف": "pba.copula.perf",
    "با_كوبولا_جاو": "pba.copula.Gau",
    "با_كوبولا_جاوسيان": "pba.copula.Gaussian",
    "با_كوبولا_فرانك": "pba.copula.Frank",
    "با_كوبولا_كلا": "pba.copula.Cla",
    "با_كوبولا_كلا_جين": "pba.copula.ClaGen",
    "با_كوبولا_كلا_ينف": "pba.copula.ClaInv",
    "با_كوبولا_كليتون": "pba.copula.Clayton",
    "با_كوبولا_كوبولا": "pba.copula.Copula",
    "با_كوبولا_كوبولا_جلب_كدف": "pba.copula.Copula.get_cdf",
    "با_كوبولا_كوبولا_جلب_ماس": "pba.copula.Copula.get_mass",
    "با_كوبولا_كوبولا_شو": "pba.copula.Copula.show",
    "با_كوبولا_كوبولا_شو_كونتاور": "pba.copula.Copula.showContour",
    "با_كوبولا_وب": "pba.copula.opp",
    "با_كوبولا_ينديب": "pba.copula.indep",
    "با_كور_سقرت": "pba.core.sqrt",
    "با_كور_متوسط": "pba.core.mean",
    "با_كور_مجموع": "pba.core.sum",
    "با_كور_مول": "pba.core.mul",
    "با_كور_ينف": "pba.core.env",
    "با_كور_ينفيلوب": "pba.core.envelope",
    "با_لوجيكال_أبداً": "pba.logical.never",
    "با_لوجيكال_دائماً": "pba.logical.always",
    "با_لوجيكال_سوميتيميس": "pba.logical.sometimes",
    "با_لوجيكال_كستيميس": "pba.logical.xtimes",
    "با_لوجيكال_لوجيكال": "pba.logical.Logical",
    "با_لوجيكال_هل_سام_اس": "pba.logical.is_same_as",
    "با_ينتيرفال_PM": "pba.interval.PM",
    "با_ينتيرفال_بم_ريبر": "pba.interval.pm_repr",
    "با_ينتيرفال_لر_ريبر": "pba.interval.lr_repr",
    "با_ينتيرفال_ينتيرفال": "pba.interval.Interval",
    "با_ينتيرفال_ينتيرفال_أضف": "pba.interval.Interval.add",
    "با_ينتيرفال_ينتيرفال_إلى_لوجيكال": "pba.interval.Interval.to_logical",
    "با_ينتيرفال_ينتيرفال_باد": "pba.interval.Interval.padd",
    "با_ينتيرفال_ينتيرفال_بديف": "pba.interval.Interval.pdiv",
    "با_ينتيرفال_ينتيرفال_بسوب": "pba.interval.Interval.psub",
    "با_ينتيرفال_ينتيرفال_بمول": "pba.interval.Interval.pmul",
    "با_ينتيرفال_ينتيرفال_تقاطع": "pba.interval.Interval.intersection",
    "با_ينتيرفال_ينتيرفال_ديف": "pba.interval.Interval.div",
    "با_ينتيرفال_ينتيرفال_ريسيب": "pba.interval.Interval.recip",
    "با_ينتيرفال_ينتيرفال_سترادليس": "pba.interval.Interval.straddles",
    "با_ينتيرفال_ينتيرفال_سترادليس_زيرو": "pba.interval.Interval.straddles_zero",
    "با_ينتيرفال_ينتيرفال_سجل": "pba.interval.Interval.log",
    "با_ينتيرفال_ينتيرفال_سقرت": "pba.interval.Interval.sqrt",
    "با_ينتيرفال_ينتيرفال_سوب": "pba.interval.Interval.sub",
    "با_ينتيرفال_ينتيرفال_عينة": "pba.interval.Interval.sample",
    "با_ينتيرفال_ينتيرفال_لو": "pba.interval.Interval.lo",
    "با_ينتيرفال_ينتيرفال_مول": "pba.interval.Interval.mul",
    "با_ينتيرفال_ينتيرفال_ميدبوينت": "pba.interval.Interval.midpoint",
    "با_ينتيرفال_ينتيرفال_هالفويدث": "pba.interval.Interval.halfwidth",
    "با_ينتيرفال_ينتيرفال_هي": "pba.interval.Interval.hi",
    "با_ينتيرفال_ينتيرفال_ود": "pba.interval.Interval.oadd",
    "با_ينتيرفال_ينتيرفال_وديف": "pba.interval.Interval.odiv",
    "با_ينتيرفال_ينتيرفال_وسوب": "pba.interval.Interval.osub",
    "با_ينتيرفال_ينتيرفال_ومول": "pba.interval.Interval.omul",
    "با_ينتيرفال_ينتيرفال_ويدث": "pba.interval.Interval.width",
    "با_ينتيرفال_ينتيرفال_يكسب": "pba.interval.Interval.exp",
    "با_ينتيرفال_ينتيرفال_يكويف": "pba.interval.Interval.equiv",
    "با_ينتيرفال_ينتيرفال_ينف": "pba.interval.Interval.env",
}

PBA_CONSTS = {
    "با_TYPE_تشيكينج": "pba.TYPE_CHECKING",
    "با_بوكس_TYPE_تشيكينج": "pba.pbox.TYPE_CHECKING",
    "با_بوكس_بوكس_STEPS": "pba.pbox.Pbox.STEPS",
    "با_بوكس_كونستروكتورس_ديستريبوتيونس_TYPE_تشيكينج": "pba.pbox_constructors.distributions.TYPE_CHECKING",
    "با_بوكس_كونستروكتورس_نون_باراميتريك_TYPE_تشيكينج": "pba.pbox_constructors.non_parametric.TYPE_CHECKING",
    "با_كور_TYPE_تشيكينج": "pba.core.TYPE_CHECKING",
    "با_لوجيكال_TYPE_تشيكينج": "pba.logical.TYPE_CHECKING",
}

IMPORT_MODULES = ['pba', 'pba.cbox', 'pba.copula', 'pba.core', 'pba.interval', 'pba.logical', 'pba.pbox', 'pba.pbox_constructors.distributions', 'pba.pbox_constructors.non_parametric', 'pba.pbox_constructors.parametric']
IMPORT_CHECK = r"(?<![\w.])(?:pba)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PBA_HELP = [
    "# pba - مكتبة pba للغة APL",
]

_PBA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pba_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PBA_CONSTS:
        return PBA_CONSTS[word]
    if word in PBA_FUNCS:
        return PBA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PBA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PBA_TOKEN.sub(_pba_replace, text)
