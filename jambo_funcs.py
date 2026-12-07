"""مولّد تلقائياً — مكتبة jambo لـ APL.

مكتبة jambo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jambo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JAMBO_FUNCS = {
    "جامبو_أنواع_جسون_ستشيما_نوع_JSON_ستشيما": "jambo.types.json_schema_type.JSONSchema",
    "جامبو_أنواع_نوع_بارسير_خيارات_نوع_بارسير_خيارات": "jambo.types.type_parser_options.TypeParserOptions",
    "جامبو_بارسير_اري_نوع_بارسير_اري_نوع_بارسير": "jambo.parser.array_type_parser.ArrayTypeParser",
    "جامبو_بارسير_اري_نوع_بارسير_اري_نوع_بارسير_فروم_بروبيرتيس_يمبل": "jambo.parser.array_type_parser.ArrayTypeParser.from_properties_impl",
    "جامبو_بارسير_الوف_نوع_بارسير_كل_من_نوع_بارسير": "jambo.parser.allof_type_parser.AllOfTypeParser",
    "جامبو_بارسير_الوف_نوع_بارسير_كل_من_نوع_بارسير_فروم_بروبيرتيس_يمبل": "jambo.parser.allof_type_parser.AllOfTypeParser.from_properties_impl",
    "جامبو_بارسير_الوف_نوع_بارسير_كل_من_نوع_بارسير_مابيد_نوع": "jambo.parser.allof_type_parser.AllOfTypeParser.mapped_type",
    "جامبو_بارسير_انيوف_نوع_بارسير_أي_من_نوع_بارسير": "jambo.parser.anyof_type_parser.AnyOfTypeParser",
    "جامبو_بارسير_انيوف_نوع_بارسير_أي_من_نوع_بارسير_فروم_بروبيرتيس_يمبل": "jambo.parser.anyof_type_parser.AnyOfTypeParser.from_properties_impl",
    "جامبو_بارسير_بولين_نوع_بارسير_بولين_نوع_بارسير": "jambo.parser.boolean_type_parser.BooleanTypeParser",
    "جامبو_بارسير_بولين_نوع_بارسير_بولين_نوع_بارسير_فروم_بروبيرتيس_يمبل": "jambo.parser.boolean_type_parser.BooleanTypeParser.from_properties_impl",
    "جامبو_بارسير_ريف_نوع_بارسير_ريف_نوع_بارسير": "jambo.parser.ref_type_parser.RefTypeParser",
    "جامبو_بارسير_ريف_نوع_بارسير_ريف_نوع_بارسير_فروم_بروبيرتيس_يمبل": "jambo.parser.ref_type_parser.RefTypeParser.from_properties_impl",
    "جامبو_بارسير_صحيح_نوع_بارسير_صحيح_نوع_بارسير": "jambo.parser.int_type_parser.IntTypeParser",
    "جامبو_بارسير_صحيح_نوع_بارسير_صحيح_نوع_بارسير_فروم_بروبيرتيس_يمبل": "jambo.parser.int_type_parser.IntTypeParser.from_properties_impl",
    "جامبو_بارسير_عشري_نوع_بارسير_عشري_نوع_بارسير": "jambo.parser.float_type_parser.FloatTypeParser",
    "جامبو_بارسير_عشري_نوع_بارسير_عشري_نوع_بارسير_فروم_بروبيرتيس_يمبل": "jambo.parser.float_type_parser.FloatTypeParser.from_properties_impl",
    "جامبو_بارسير_كونست_نوع_بارسير_كونست_نوع_بارسير": "jambo.parser.const_type_parser.ConstTypeParser",
    "جامبو_بارسير_كونست_نوع_بارسير_كونست_نوع_بارسير_فروم_بروبيرتيس_يمبل": "jambo.parser.const_type_parser.ConstTypeParser.from_properties_impl",
    "جامبو_بارسير_نص_نوع_بارسير_نص_نوع_بارسير": "jambo.parser.string_type_parser.StringTypeParser",
    "جامبو_بارسير_نص_نوع_بارسير_نص_نوع_بارسير_فروم_بروبيرتيس_يمبل": "jambo.parser.string_type_parser.StringTypeParser.from_properties_impl",
    "جامبو_بارسير_نول_نوع_بارسير_نول_نوع_بارسير": "jambo.parser.null_type_parser.NullTypeParser",
    "جامبو_بارسير_نول_نوع_بارسير_نول_نوع_بارسير_فروم_بروبيرتيس_يمبل": "jambo.parser.null_type_parser.NullTypeParser.from_properties_impl",
    "جامبو_بارسير_وبجيكت_نوع_بارسير_وبجيكت_نوع_بارسير": "jambo.parser.object_type_parser.ObjectTypeParser",
    "جامبو_بارسير_وبجيكت_نوع_بارسير_وبجيكت_نوع_بارسير_إلى_موديل": "jambo.parser.object_type_parser.ObjectTypeParser.to_model",
    "جامبو_بارسير_وبجيكت_نوع_بارسير_وبجيكت_نوع_بارسير_فروم_بروبيرتيس_يمبل": "jambo.parser.object_type_parser.ObjectTypeParser.from_properties_impl",
    "جامبو_بارسير_ونيوف_نوع_بارسير_واحد_من_نوع_بارسير": "jambo.parser.oneof_type_parser.OneOfTypeParser",
    "جامبو_بارسير_ونيوف_نوع_بارسير_واحد_من_نوع_بارسير_فروم_بروبيرتيس_يمبل": "jambo.parser.oneof_type_parser.OneOfTypeParser.from_properties_impl",
    "جامبو_بارسير_ينوم_نوع_بارسير_ينوم_نوع_بارسير": "jambo.parser.enum_type_parser.EnumTypeParser",
    "جامبو_بارسير_ينوم_نوع_بارسير_ينوم_نوع_بارسير_فروم_بروبيرتيس_يمبل": "jambo.parser.enum_type_parser.EnumTypeParser.from_properties_impl",
    "جامبو_ستشيما_كونفيرتير_ستشيما_كونفيرتير": "jambo.schema_converter.SchemaConverter",
    "جامبو_ستشيما_كونفيرتير_ستشيما_كونفيرتير_امسح_ريف_ذاكرة_مؤقتة": "jambo.schema_converter.SchemaConverter.clear_ref_cache",
    "جامبو_ستشيما_كونفيرتير_ستشيما_كونفيرتير_بويلد": "jambo.schema_converter.SchemaConverter.build",
    "جامبو_ستشيما_كونفيرتير_ستشيما_كونفيرتير_بويلد_ويث_ذاكرة_مؤقتة": "jambo.schema_converter.SchemaConverter.build_with_cache",
    "جامبو_ستشيما_كونفيرتير_ستشيما_كونفيرتير_جلب_مخزّن_ريف": "jambo.schema_converter.SchemaConverter.get_cached_ref",
    "جامبو_يكسيبتيونس_ونسوبورتيد_ستشيما_استثناء_ونسوبورتيد_ستشيما_استثناء": "jambo.exceptions.unsupported_schema_exception.UnsupportedSchemaException",
    "جامبو_يكسيبتيونس_ينتيرنال_اسيرتيون_استثناء_ينتيرنال_اسيرتيون_استثناء": "jambo.exceptions.internal_assertion_exception.InternalAssertionException",
    "جامبو_يكسيبتيونس_ينفاليد_ستشيما_استثناء_ينفاليد_ستشيما_استثناء": "jambo.exceptions.invalid_schema_exception.InvalidSchemaException",
}

JAMBO_CONSTS = {
}

IMPORT_MODULES = ['jambo', 'jambo.exceptions.internal_assertion_exception', 'jambo.exceptions.invalid_schema_exception', 'jambo.exceptions.unsupported_schema_exception', 'jambo.parser.allof_type_parser', 'jambo.parser.anyof_type_parser', 'jambo.parser.array_type_parser', 'jambo.parser.boolean_type_parser', 'jambo.parser.const_type_parser', 'jambo.parser.enum_type_parser', 'jambo.parser.float_type_parser', 'jambo.parser.int_type_parser', 'jambo.parser.null_type_parser', 'jambo.parser.object_type_parser', 'jambo.parser.oneof_type_parser', 'jambo.parser.ref_type_parser', 'jambo.parser.string_type_parser', 'jambo.schema_converter', 'jambo.types.json_schema_type', 'jambo.types.type_parser_options']
IMPORT_CHECK = r"(?<![\w.])(?:jambo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JAMBO_HELP = [
    "# jambo - مكتبة jambo للغة APL",
]

_JAMBO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jambo_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JAMBO_CONSTS:
        return JAMBO_CONSTS[word]
    if word in JAMBO_FUNCS:
        return JAMBO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JAMBO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JAMBO_TOKEN.sub(_jambo_replace, text)
