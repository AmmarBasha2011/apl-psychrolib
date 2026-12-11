"""مولّد تلقائياً — مكتبة psychrolib لـ APL.

مكتبة psychrolib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية psychrolib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PSYCHROLIB_FUNCS = {
    "بسيتشروليب_جلب_T_دري_بولب_فروم_مويست_ير_فولوم_اند_هوم_راتيو": "psychrolib.GetTDryBulbFromMoistAirVolumeAndHumRatio",
    "بسيتشروليب_جلب_T_دري_بولب_فروم_ينثالبي_اند_هوم_راتيو": "psychrolib.GetTDryBulbFromEnthalpyAndHumRatio",
    "بسيتشروليب_جلب_T_ديو_بوينت_فروم_T_ويت_بولب": "psychrolib.GetTDewPointFromTWetBulb",
    "بسيتشروليب_جلب_T_ديو_بوينت_فروم_ريل_هوم": "psychrolib.GetTDewPointFromRelHum",
    "بسيتشروليب_جلب_T_ديو_بوينت_فروم_فاب_بريس": "psychrolib.GetTDewPointFromVapPres",
    "بسيتشروليب_جلب_T_ديو_بوينت_فروم_هوم_راتيو": "psychrolib.GetTDewPointFromHumRatio",
    "بسيتشروليب_جلب_T_رانكين_فروم_T_فاهرينهيت": "psychrolib.GetTRankineFromTFahrenheit",
    "بسيتشروليب_جلب_T_سيلسيوس_فروم_T_كيلفين": "psychrolib.GetTCelsiusFromTKelvin",
    "بسيتشروليب_جلب_T_فاهرينهيت_فروم_T_رانكين": "psychrolib.GetTFahrenheitFromTRankine",
    "بسيتشروليب_جلب_T_كيلفين_فروم_T_سيلسيوس": "psychrolib.GetTKelvinFromTCelsius",
    "بسيتشروليب_جلب_T_ويت_بولب_فروم_T_ديو_بوينت": "psychrolib.GetTWetBulbFromTDewPoint",
    "بسيتشروليب_جلب_T_ويت_بولب_فروم_ريل_هوم": "psychrolib.GetTWetBulbFromRelHum",
    "بسيتشروليب_جلب_T_ويت_بولب_فروم_هوم_راتيو": "psychrolib.GetTWetBulbFromHumRatio",
    "بسيتشروليب_جلب_دري_ير_دينسيتي": "psychrolib.GetDryAirDensity",
    "بسيتشروليب_جلب_دري_ير_فولوم": "psychrolib.GetDryAirVolume",
    "بسيتشروليب_جلب_دري_ير_ينثالبي": "psychrolib.GetDryAirEnthalpy",
    "بسيتشروليب_جلب_ديجري_من_ساتوراتيون": "psychrolib.GetDegreeOfSaturation",
    "بسيتشروليب_جلب_ريل_هوم_فروم_T_ديو_بوينت": "psychrolib.GetRelHumFromTDewPoint",
    "بسيتشروليب_جلب_ريل_هوم_فروم_T_ويت_بولب": "psychrolib.GetRelHumFromTWetBulb",
    "بسيتشروليب_جلب_ريل_هوم_فروم_فاب_بريس": "psychrolib.GetRelHumFromVapPres",
    "بسيتشروليب_جلب_ريل_هوم_فروم_هوم_راتيو": "psychrolib.GetRelHumFromHumRatio",
    "بسيتشروليب_جلب_سات_فاب_بريس": "psychrolib.GetSatVapPres",
    "بسيتشروليب_جلب_سات_هوم_راتيو": "psychrolib.GetSatHumRatio",
    "بسيتشروليب_جلب_سات_ير_ينثالبي": "psychrolib.GetSatAirEnthalpy",
    "بسيتشروليب_جلب_سبيسيفيك_هوم_فروم_هوم_راتيو": "psychrolib.GetSpecificHumFromHumRatio",
    "بسيتشروليب_جلب_ستاتيون_بريسور": "psychrolib.GetStationPressure",
    "بسيتشروليب_جلب_ستاندارد_اتم_بريسور": "psychrolib.GetStandardAtmPressure",
    "بسيتشروليب_جلب_ستاندارد_اتم_تيمبيراتور": "psychrolib.GetStandardAtmTemperature",
    "بسيتشروليب_جلب_سي_ليفيل_بريسور": "psychrolib.GetSeaLevelPressure",
    "بسيتشروليب_جلب_فاب_بريس_فروم_T_ديو_بوينت": "psychrolib.GetVapPresFromTDewPoint",
    "بسيتشروليب_جلب_فاب_بريس_فروم_ريل_هوم": "psychrolib.GetVapPresFromRelHum",
    "بسيتشروليب_جلب_فاب_بريس_فروم_هوم_راتيو": "psychrolib.GetVapPresFromHumRatio",
    "بسيتشروليب_جلب_فابور_بريسور_ديفيسيت": "psychrolib.GetVaporPressureDeficit",
    "بسيتشروليب_جلب_مويست_ير_دينسيتي": "psychrolib.GetMoistAirDensity",
    "بسيتشروليب_جلب_مويست_ير_فولوم": "psychrolib.GetMoistAirVolume",
    "بسيتشروليب_جلب_مويست_ير_ينثالبي": "psychrolib.GetMoistAirEnthalpy",
    "بسيتشروليب_جلب_هوم_راتيو_فروم_T_ديو_بوينت": "psychrolib.GetHumRatioFromTDewPoint",
    "بسيتشروليب_جلب_هوم_راتيو_فروم_T_ويت_بولب": "psychrolib.GetHumRatioFromTWetBulb",
    "بسيتشروليب_جلب_هوم_راتيو_فروم_ريل_هوم": "psychrolib.GetHumRatioFromRelHum",
    "بسيتشروليب_جلب_هوم_راتيو_فروم_سبيسيفيك_هوم": "psychrolib.GetHumRatioFromSpecificHum",
    "بسيتشروليب_جلب_هوم_راتيو_فروم_فاب_بريس": "psychrolib.GetHumRatioFromVapPres",
    "بسيتشروليب_جلب_هوم_راتيو_فروم_ينثالبي_اند_T_دري_بولب": "psychrolib.GetHumRatioFromEnthalpyAndTDryBulb",
    "بسيتشروليب_جلب_ونيت_سيستيم": "psychrolib.GetUnitSystem",
    "بسيتشروليب_د_لن_بوس": "psychrolib.dLnPws_",
    "بسيتشروليب_ضبط_ونيت_سيستيم": "psychrolib.SetUnitSystem",
    "بسيتشروليب_كالك_بسيتشروميتريكس_فروم_T_ديو_بوينت": "psychrolib.CalcPsychrometricsFromTDewPoint",
    "بسيتشروليب_كالك_بسيتشروميتريكس_فروم_T_ويت_بولب": "psychrolib.CalcPsychrometricsFromTWetBulb",
    "بسيتشروليب_كالك_بسيتشروميتريكس_فروم_ريل_هوم": "psychrolib.CalcPsychrometricsFromRelHum",
    "بسيتشروليب_هل_IP": "psychrolib.isIP",
    "بسيتشروليب_ونيت_سيستيم": "psychrolib.UnitSystem",
}

PSYCHROLIB_CONSTS = {
    "بسيتشروليب_MAX_ITER_COUNT": "psychrolib.MAX_ITER_COUNT",
    "بسيتشروليب_MIN_HUM_RATIO": "psychrolib.MIN_HUM_RATIO",
    "بسيتشروليب_R_DA_IP": "psychrolib.R_DA_IP",
    "بسيتشروليب_R_DA_SI": "psychrolib.R_DA_SI",
    "بسيتشروليب_ZERO_سيلسيوس_AS_كيلفين": "psychrolib.ZERO_CELSIUS_AS_KELVIN",
    "بسيتشروليب_ZERO_فاهرينهيت_AS_رانكين": "psychrolib.ZERO_FAHRENHEIT_AS_RANKINE",
    "بسيتشروليب_بسيتشروليب_توليرانك": "psychrolib.PSYCHROLIB_TOLERANCE",
    "بسيتشروليب_تريبل_POINT_WATER_IP": "psychrolib.TRIPLE_POINT_WATER_IP",
    "بسيتشروليب_تريبل_POINT_WATER_SI": "psychrolib.TRIPLE_POINT_WATER_SI",
    "بسيتشروليب_فريزينج_POINT_WATER_IP": "psychrolib.FREEZING_POINT_WATER_IP",
    "بسيتشروليب_فريزينج_POINT_WATER_SI": "psychrolib.FREEZING_POINT_WATER_SI",
}

IMPORT_MODULES = ['psychrolib']
IMPORT_CHECK = r"(?<![\w.])(?:psychrolib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PSYCHROLIB_HELP = [
    "# psychrolib - مكتبة psychrolib للغة APL",
]

_PSYCHROLIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _psychrolib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PSYCHROLIB_CONSTS:
        return PSYCHROLIB_CONSTS[word]
    if word in PSYCHROLIB_FUNCS:
        return PSYCHROLIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PSYCHROLIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PSYCHROLIB_TOKEN.sub(_psychrolib_replace, text)
