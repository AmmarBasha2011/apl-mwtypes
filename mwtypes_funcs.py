"""مولّد تلقائياً — مكتبة mwtypes لـ APL.

مكتبة mwtypes للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mwtypes، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MWTYPES_FUNCS = {
    "موتيبيس_باج_باج": "mwtypes.page.Page",
    "موتيبيس_باج_باج_ينيتياليز": "mwtypes.page.Page.initialize",
    "موتيبيس_تيميستامب_تيميستامب": "mwtypes.timestamp.Timestamp",
    "موتيبيس_تيميستامب_تيميستامب_إلى_جسون": "mwtypes.timestamp.Timestamp.to_json",
    "موتيبيس_تيميستامب_تيميستامب_ستربتيم": "mwtypes.timestamp.Timestamp.strptime",
    "موتيبيس_تيميستامب_تيميستامب_سترفتيم": "mwtypes.timestamp.Timestamp.strftime",
    "موتيبيس_تيميستامب_تيميستامب_شورت_فورمات": "mwtypes.timestamp.Timestamp.short_format",
    "موتيبيس_تيميستامب_تيميستامب_فروم_تاريخ_ووقت": "mwtypes.timestamp.Timestamp.from_datetime",
    "موتيبيس_تيميستامب_تيميستامب_فروم_جسون": "mwtypes.timestamp.Timestamp.from_json",
    "موتيبيس_تيميستامب_تيميستامب_فروم_نص": "mwtypes.timestamp.Timestamp.from_string",
    "موتيبيس_تيميستامب_تيميستامب_فروم_وقت_ستروكت": "mwtypes.timestamp.Timestamp.from_time_struct",
    "موتيبيس_تيميستامب_تيميستامب_فروم_ونيكس": "mwtypes.timestamp.Timestamp.from_unix",
    "موتيبيس_تيميستامب_تيميستامب_لونج_فورمات": "mwtypes.timestamp.Timestamp.long_format",
    "موتيبيس_تيميستامب_تيميستامب_ونيكس": "mwtypes.timestamp.Timestamp.unix",
    "موتيبيس_تيميستامب_تيميستامب_ينيتياليز": "mwtypes.timestamp.Timestamp.initialize",
    "موتيبيس_ريفيسيون_ديليتيد": "mwtypes.revision.Deleted",
    "موتيبيس_ريفيسيون_ديليتيد_فروم_صحيح": "mwtypes.revision.Deleted.from_int",
    "موتيبيس_ريفيسيون_ديليتيد_ينيتياليز": "mwtypes.revision.Deleted.initialize",
    "موتيبيس_ريفيسيون_ريفيسيون": "mwtypes.revision.Revision",
    "موتيبيس_ريفيسيون_ريفيسيون_ينيتياليز": "mwtypes.revision.Revision.initialize",
    "موتيبيس_سجل_عنصر_باج": "mwtypes.log_item.Page",
    "موتيبيس_سجل_عنصر_باج_ينيتياليز": "mwtypes.log_item.Page.initialize",
    "موتيبيس_سجل_عنصر_ديليتيد": "mwtypes.log_item.Deleted",
    "موتيبيس_سجل_عنصر_ديليتيد_فروم_صحيح": "mwtypes.log_item.Deleted.from_int",
    "موتيبيس_سجل_عنصر_ديليتيد_ينيتياليز": "mwtypes.log_item.Deleted.initialize",
    "موتيبيس_سجل_عنصر_سجل_عنصر": "mwtypes.log_item.LogItem",
    "موتيبيس_سجل_عنصر_سجل_عنصر_ينيتياليز": "mwtypes.log_item.LogItem.initialize",
    "موتيبيس_سلوتس_سلوتس": "mwtypes.slots.Slots",
    "موتيبيس_سلوتس_سلوتس_جلب": "mwtypes.slots.Slots.get",
    "موتيبيس_سلوتس_سلوتس_ينيتياليز": "mwtypes.slots.Slots.initialize",
    "موتيبيس_سلوتس_كونتينت": "mwtypes.slots.Content",
    "موتيبيس_سلوتس_كونتينت_ينيتياليز": "mwtypes.slots.Content.initialize",
    "موتيبيس_فيليس_ب_7_ز_ريدير": "mwtypes.files.p7z.reader",
    "موتيبيس_فيليس_فونكتيونس_اوتبوت_دير_مسار": "mwtypes.files.functions.output_dir_path",
    "موتيبيس_فيليس_فونكتيونس_بلين_ريدير": "mwtypes.files.functions.plain_reader",
    "موتيبيس_فيليس_فونكتيونس_بلين_وريتير": "mwtypes.files.functions.plain_writer",
    "موتيبيس_فيليس_فونكتيونس_ريدير": "mwtypes.files.functions.reader",
    "موتيبيس_فيليس_فونكتيونس_كونكات": "mwtypes.files.functions.concat",
    "موتيبيس_فيليس_فونكتيونس_كونكاتيناتينج_نص_ريدير": "mwtypes.files.functions.ConcatinatingTextReader",
    "موتيبيس_فيليس_فونكتيونس_كونكاتيناتينج_نص_ريدير_اقرأ": "mwtypes.files.functions.ConcatinatingTextReader.read",
    "موتيبيس_فيليس_فونكتيونس_كونكاتيناتينج_نص_ريدير_ريدلين": "mwtypes.files.functions.ConcatinatingTextReader.readline",
    "موتيبيس_فيليس_فونكتيونس_نورماليز_دير": "mwtypes.files.functions.normalize_dir",
    "موتيبيس_فيليس_فونكتيونس_نورماليز_مسار": "mwtypes.files.functions.normalize_path",
    "موتيبيس_فيليس_فونكتيونس_وريتير": "mwtypes.files.functions.writer",
    "موتيبيس_فيليس_فونكتيونس_يكستراكت_يكستينسيون": "mwtypes.files.functions.extract_extension",
    "موتيبيس_ناميسباك_ناميسباك": "mwtypes.namespace.Namespace",
    "موتيبيس_ناميسباك_ناميسباك_ينيتياليز": "mwtypes.namespace.Namespace.initialize",
    "موتيبيس_نص_نوع_نص_نوع": "mwtypes.string_type.StringType",
    "موتيبيس_نص_نوع_نص_نوع_إلى_جسون": "mwtypes.string_type.StringType.to_json",
    "موتيبيس_نص_نوع_نص_نوع_فروم_جسون": "mwtypes.string_type.StringType.from_json",
    "موتيبيس_وبلود_وبلود": "mwtypes.upload.Upload",
    "موتيبيس_وبلود_وبلود_ينيتياليز": "mwtypes.upload.Upload.initialize",
    "موتيبيس_وتيل_لاشيء_ور": "mwtypes.util.none_or",
    "موتيبيس_وسير_وسير": "mwtypes.user.User",
    "موتيبيس_وسير_وسير_ينيتياليز": "mwtypes.user.User.initialize",
    "موتيبيس_يرورس_ملف_نوع_خطأ": "mwtypes.errors.FileTypeError",
}

MWTYPES_CONSTS = {
    "موتيبيس_تيميستامب_LONG_MW_TIME_نص": "mwtypes.timestamp.LONG_MW_TIME_STRING",
    "موتيبيس_تيميستامب_SHORT_MW_TIME_نص": "mwtypes.timestamp.SHORT_MW_TIME_STRING",
}

IMPORT_MODULES = ['mwtypes', 'mwtypes.errors', 'mwtypes.files.functions', 'mwtypes.files.p7z', 'mwtypes.log_item', 'mwtypes.namespace', 'mwtypes.page', 'mwtypes.revision', 'mwtypes.slots', 'mwtypes.string_type', 'mwtypes.timestamp', 'mwtypes.upload', 'mwtypes.user', 'mwtypes.util']
IMPORT_CHECK = r"(?<![\w.])(?:mwtypes)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MWTYPES_HELP = [
    "# mwtypes - مكتبة mwtypes للغة APL",
]

_MWTYPES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mwtypes_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MWTYPES_CONSTS:
        return MWTYPES_CONSTS[word]
    if word in MWTYPES_FUNCS:
        return MWTYPES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MWTYPES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MWTYPES_TOKEN.sub(_mwtypes_replace, text)
