"""مولّد تلقائياً — مكتبة nepali_datetime لـ APL.

مكتبة nepali_datetime للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nepali_datetime، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NEPALI_DATETIME_FUNCS = {
    "نيبالي_تاريخ_ووقت_تاريخ": "nepali_datetime.date",
    "نيبالي_تاريخ_ووقت_تاريخ_إلى_تاريخ_ووقت_تاريخ": "nepali_datetime.date.to_datetime_date",
    "نيبالي_تاريخ_ووقت_تاريخ_تودي": "nepali_datetime.date.today",
    "نيبالي_تاريخ_ووقت_تاريخ_توردينال": "nepali_datetime.date.toordinal",
    "نيبالي_تاريخ_ووقت_تاريخ_تيميتوبل": "nepali_datetime.date.timetuple",
    "نيبالي_تاريخ_ووقت_تاريخ_ريبلاك": "nepali_datetime.date.replace",
    "نيبالي_تاريخ_ووقت_تاريخ_سترفتيم": "nepali_datetime.date.strftime",
    "نيبالي_تاريخ_ووقت_تاريخ_فروم_تاريخ_ووقت_تاريخ": "nepali_datetime.date.from_datetime_date",
    "نيبالي_تاريخ_ووقت_تاريخ_فرومتيميستامب": "nepali_datetime.date.fromtimestamp",
    "نيبالي_تاريخ_ووقت_تاريخ_فروموردينال": "nepali_datetime.date.fromordinal",
    "نيبالي_تاريخ_ووقت_تاريخ_كاليندار": "nepali_datetime.date.calendar",
    "نيبالي_تاريخ_ووقت_تاريخ_كتيم": "nepali_datetime.date.ctime",
    "نيبالي_تاريخ_ووقت_تاريخ_ووقت": "nepali_datetime.datetime",
    "نيبالي_تاريخ_ووقت_تاريخ_ووقت_إلى_تاريخ_ووقت_تاريخ_ووقت": "nepali_datetime.datetime.to_datetime_datetime",
    "نيبالي_تاريخ_ووقت_تاريخ_ووقت_استيميزون": "nepali_datetime.datetime.astimezone",
    "نيبالي_تاريخ_ووقت_تاريخ_ووقت_تاريخ": "nepali_datetime.datetime.date",
    "نيبالي_تاريخ_ووقت_تاريخ_ووقت_تزنام": "nepali_datetime.datetime.tzname",
    "نيبالي_تاريخ_ووقت_تاريخ_ووقت_تيميتز": "nepali_datetime.datetime.timetz",
    "نيبالي_تاريخ_ووقت_تاريخ_ووقت_تيميتوبل": "nepali_datetime.datetime.timetuple",
    "نيبالي_تاريخ_ووقت_تاريخ_ووقت_تيميستامب": "nepali_datetime.datetime.timestamp",
    "نيبالي_تاريخ_ووقت_تاريخ_ووقت_دست": "nepali_datetime.datetime.dst",
    "نيبالي_تاريخ_ووقت_تاريخ_ووقت_ريبلاك": "nepali_datetime.datetime.replace",
    "نيبالي_تاريخ_ووقت_تاريخ_ووقت_ستربتيم": "nepali_datetime.datetime.strptime",
    "نيبالي_تاريخ_ووقت_تاريخ_ووقت_فروم_تاريخ_ووقت_تاريخ_ووقت": "nepali_datetime.datetime.from_datetime_datetime",
    "نيبالي_تاريخ_ووقت_تاريخ_ووقت_فرومتيميستامب": "nepali_datetime.datetime.fromtimestamp",
    "نيبالي_تاريخ_ووقت_تاريخ_ووقت_كتيم": "nepali_datetime.datetime.ctime",
    "نيبالي_تاريخ_ووقت_تاريخ_ووقت_كومبين": "nepali_datetime.datetime.combine",
    "نيبالي_تاريخ_ووقت_تاريخ_ووقت_نو": "nepali_datetime.datetime.now",
    "نيبالي_تاريخ_ووقت_تاريخ_ووقت_وتكتيميتوبل": "nepali_datetime.datetime.utctimetuple",
    "نيبالي_تاريخ_ووقت_تاريخ_ووقت_وتكفرومتيميستامب": "nepali_datetime.datetime.utcfromtimestamp",
    "نيبالي_تاريخ_ووقت_تاريخ_ووقت_وتكنو": "nepali_datetime.datetime.utcnow",
    "نيبالي_تاريخ_ووقت_تاريخ_ووقت_وتكوفسيت": "nepali_datetime.datetime.utcoffset",
    "نيبالي_تاريخ_ووقت_تاريخ_ووقت_وقت": "nepali_datetime.datetime.time",
    "نيبالي_تاريخ_ووقت_تاريخ_ووقت_يسوفورمات": "nepali_datetime.datetime.isoformat",
    "نيبالي_تاريخ_ووقت_تاريخ_ويكدي": "nepali_datetime.date.weekday",
    "نيبالي_تاريخ_ووقت_تاريخ_يسوفورمات": "nepali_datetime.date.isoformat",
    "نيبالي_تاريخ_ووقت_تاريخ_يسوكاليندار": "nepali_datetime.date.isocalendar",
    "نيبالي_تاريخ_ووقت_تاريخ_يسويكدي": "nepali_datetime.date.isoweekday",
    "نيبالي_تاريخ_ووقت_وتك0545": "nepali_datetime.UTC0545",
    "نيبالي_تاريخ_ووقت_وتك0545_تزنام": "nepali_datetime.UTC0545.tzname",
    "نيبالي_تاريخ_ووقت_وتك0545_دست": "nepali_datetime.UTC0545.dst",
    "نيبالي_تاريخ_ووقت_وتك0545_فروموتك": "nepali_datetime.UTC0545.fromutc",
    "نيبالي_تاريخ_ووقت_وتك0545_وتكوفسيت": "nepali_datetime.UTC0545.utcoffset",
}

NEPALI_DATETIME_CONSTS = {
    "نيبالي_تاريخ_ووقت_NEPAL_TIME_UTC_وفسيت": "nepali_datetime.NEPAL_TIME_UTC_OFFSET",
    "نيبالي_تاريخ_ووقت_إعداد_BASE_DIR": "nepali_datetime.config.BASE_DIR",
    "نيبالي_تاريخ_ووقت_إعداد_كاليندار_PATH": "nepali_datetime.config.CALENDAR_PATH",
    "نيبالي_تاريخ_ووقت_كاليندار_PATH": "nepali_datetime.CALENDAR_PATH",
    "نيبالي_تاريخ_ووقت_ماكسير": "nepali_datetime.MAXYEAR",
    "نيبالي_تاريخ_ووقت_مينير": "nepali_datetime.MINYEAR",
}

IMPORT_MODULES = ['nepali_datetime', 'nepali_datetime.config']
IMPORT_CHECK = r"(?<![\w.])(?:nepali_datetime)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NEPALI_DATETIME_HELP = [
    "# nepali_datetime - مكتبة nepali_datetime للغة APL",
]

_NEPALI_DATETIME_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nepali_datetime_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NEPALI_DATETIME_CONSTS:
        return NEPALI_DATETIME_CONSTS[word]
    if word in NEPALI_DATETIME_FUNCS:
        return NEPALI_DATETIME_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NEPALI_DATETIME_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NEPALI_DATETIME_TOKEN.sub(_nepali_datetime_replace, text)
