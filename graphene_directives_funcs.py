"""مولّد تلقائياً — مكتبة graphene_directives لـ APL.

مكتبة graphene_directives للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية graphene_directives، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GRAPHENE_DIRECTIVES_FUNCS = {
    "جرافين_ديريكتيفيس_بارسيرس_ارج_سناك_كاس": "graphene_directives.parsers.arg_snake_case",
    "جرافين_ديريكتيفيس_بارسيرس_ارج_كاميل_كاس": "graphene_directives.parsers.arg_camel_case",
    "جرافين_ديريكتيفيس_بارسيرس_بارس_ارجومينت_قيم": "graphene_directives.parsers.parse_argument_values",
    "جرافين_ديريكتيفيس_بارسيرس_مدّد_ستشيما_نص": "graphene_directives.parsers.extend_schema_string",
    "جرافين_ديريكتيفيس_بارسيرس_مزخرف_نص": "graphene_directives.parsers.decorator_string",
    "جرافين_ديريكتيفيس_بارسيرس_ينبوت_نوع_إلى_فيلدس_نص": "graphene_directives.parsers.input_type_to_fields_string",
    "جرافين_ديريكتيفيس_بارسيرس_ينتيتي_نوع_إلى_فيلدس_نص": "graphene_directives.parsers.entity_type_to_fields_string",
    "جرافين_ديريكتيفيس_بارسيرس_ينوم_نوع_إلى_فيلدس_نص": "graphene_directives.parsers.enum_type_to_fields_string",
    "جرافين_ديريكتيفيس_بيانات_موديلس_ستشيما_ديريكتيف_ستشيما_ديريكتيف": "graphene_directives.data_models.schema_directive.SchemaDirective",
    "جرافين_ديريكتيفيس_بيانات_موديلس_كوستوم_ديريكتيف_ميتا_كوستوم_ديريكتيف_ميتا": "graphene_directives.data_models.custom_directive_meta.CustomDirectiveMeta",
    "جرافين_ديريكتيفيس_ستشيما_ستشيما": "graphene_directives.schema.Schema",
    "جرافين_ديريكتيفيس_ستشيما_ستشيما_أضف_نون_فيلد_ديكوراتورس": "graphene_directives.schema.Schema.add_non_field_decorators",
    "جرافين_ديريكتيفيس_ستشيما_ستشيما_جلب_ديريكتيفيس_وسيد": "graphene_directives.schema.Schema.get_directives_used",
    "جرافين_ديريكتيفيس_ستشيما_ستشيما_فيلد_اسم_إلى_نوع_اتريبوت": "graphene_directives.schema.Schema.field_name_to_type_attribute",
    "جرافين_ديريكتيفيس_ستشيما_ستشيما_نوع_اتريبوت_إلى_فيلد_اسم": "graphene_directives.schema.Schema.type_attribute_to_field_name",
    "جرافين_ديريكتيفيس_كونستانتس_ديريكتيف_لوكاتيون": "graphene_directives.constants.DirectiveLocation",
    "جرافين_ديريكتيفيس_كونستانتس_ديريكتيف_لوكاتيون_إلى_جرافين_ديريكتيف_لوكاتيون": "graphene_directives.constants.DirectiveLocation.to_graphene_directive_location",
    "جرافين_ديريكتيفيس_مين_بويلد_ستشيما": "graphene_directives.main.build_schema",
    "جرافين_ديريكتيفيس_وتيلس_جلب_سينجل_فيلد_نوع": "graphene_directives.utils.get_single_field_type",
    "جرافين_ديريكتيفيس_وتيلس_جلب_فيلد_اتريبوت_قيمة": "graphene_directives.utils.get_field_attribute_value",
    "جرافين_ديريكتيفيس_وتيلس_جلب_نون_فيلد_اتريبوت_قيمة": "graphene_directives.utils.get_non_field_attribute_value",
    "جرافين_ديريكتيفيس_وتيلس_ضبط_اتريبوت_قيمة": "graphene_directives.utils.set_attribute_value",
    "جرافين_ديريكتيفيس_وتيلس_فيلد_اتريبوت_اسم": "graphene_directives.utils.field_attribute_name",
    "جرافين_ديريكتيفيس_وتيلس_نون_فيلد_اتريبوت_اسم": "graphene_directives.utils.non_field_attribute_name",
    "جرافين_ديريكتيفيس_وتيلس_يملك_فيلد_اتريبوت": "graphene_directives.utils.has_field_attribute",
    "جرافين_ديريكتيفيس_وتيلس_يملك_نون_فيلد_اتريبوت": "graphene_directives.utils.has_non_field_attribute",
    "جرافين_ديريكتيفيس_يكسيبتيونس_ديريكتيف_فاليداتيون_خطأ": "graphene_directives.exceptions.DirectiveValidationError",
    "جرافين_ديريكتيفيس_يكسيبتيونس_ديريكتيف_كوستوم_فاليداتيون_خطأ": "graphene_directives.exceptions.DirectiveCustomValidationError",
    "جرافين_ديريكتيفيس_يكسيبتيونس_ديريكتيف_ينفاليد_ارج_قيمة_نوع_خطأ": "graphene_directives.exceptions.DirectiveInvalidArgValueTypeError",
    "جرافين_ديريكتيفيس_يكسيبتيونس_ديريكتيف_ينفاليد_ارج_نوع_خطأ": "graphene_directives.exceptions.DirectiveInvalidArgTypeError",
    "جرافين_ديريكتيفيس_يكسيبتيونس_ديريكتيف_ينفاليد_نوع_خطأ": "graphene_directives.exceptions.DirectiveInvalidTypeError",
}

GRAPHENE_DIRECTIVES_CONSTS = {
}

IMPORT_MODULES = ['graphene_directives', 'graphene_directives.constants', 'graphene_directives.data_models.custom_directive_meta', 'graphene_directives.data_models.schema_directive', 'graphene_directives.directive', 'graphene_directives.exceptions', 'graphene_directives.main', 'graphene_directives.parsers', 'graphene_directives.schema', 'graphene_directives.utils']
IMPORT_CHECK = r"(?<![\w.])(?:graphene_directives)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GRAPHENE_DIRECTIVES_HELP = [
    "# graphene_directives - مكتبة graphene_directives للغة APL",
]

_GRAPHENE_DIRECTIVES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _graphene_directives_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GRAPHENE_DIRECTIVES_CONSTS:
        return GRAPHENE_DIRECTIVES_CONSTS[word]
    if word in GRAPHENE_DIRECTIVES_FUNCS:
        return GRAPHENE_DIRECTIVES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GRAPHENE_DIRECTIVES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GRAPHENE_DIRECTIVES_TOKEN.sub(_graphene_directives_replace, text)
