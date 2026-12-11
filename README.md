# مكتبة graphene_directives للغة APL

مكتبة graphene_directives للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `graphene_directives`.

## التثبيت

```
عمار مكتبة تحميل graphene_directives
```

أو من داخل مشروعك:

```apl
استورد graphene_directives
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `graphene_directives`، فلازم تكون متسطبة:

```
pip install graphene-directives
```

## الكلمات اللي بتضيفها

**31 عنصراً عربياً** (الدوال: 31، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جرافين_ديريكتيفيس_بارسيرس_ارج_سناك_كاس` | `graphene_directives.parsers.arg_snake_case` | دالة |
| `جرافين_ديريكتيفيس_بارسيرس_ارج_كاميل_كاس` | `graphene_directives.parsers.arg_camel_case` | دالة |
| `جرافين_ديريكتيفيس_بارسيرس_بارس_ارجومينت_قيم` | `graphene_directives.parsers.parse_argument_values` | دالة |
| `جرافين_ديريكتيفيس_بارسيرس_مدّد_ستشيما_نص` | `graphene_directives.parsers.extend_schema_string` | دالة |
| `جرافين_ديريكتيفيس_بارسيرس_مزخرف_نص` | `graphene_directives.parsers.decorator_string` | دالة |
| `جرافين_ديريكتيفيس_بارسيرس_ينبوت_نوع_إلى_فيلدس_نص` | `graphene_directives.parsers.input_type_to_fields_string` | دالة |
| `جرافين_ديريكتيفيس_بارسيرس_ينتيتي_نوع_إلى_فيلدس_نص` | `graphene_directives.parsers.entity_type_to_fields_string` | دالة |
| `جرافين_ديريكتيفيس_بارسيرس_ينوم_نوع_إلى_فيلدس_نص` | `graphene_directives.parsers.enum_type_to_fields_string` | دالة |
| `جرافين_ديريكتيفيس_بيانات_موديلس_ستشيما_ديريكتيف_ستشيما_ديريكتيف` | `graphene_directives.data_models.schema_directive.SchemaDirective` | دالة |
| `جرافين_ديريكتيفيس_بيانات_موديلس_كوستوم_ديريكتيف_ميتا_كوستوم_ديريكتيف_ميتا` | `graphene_directives.data_models.custom_directive_meta.CustomDirectiveMeta` | دالة |
| `جرافين_ديريكتيفيس_ستشيما_ستشيما` | `graphene_directives.schema.Schema` | دالة |
| `جرافين_ديريكتيفيس_ستشيما_ستشيما_أضف_نون_فيلد_ديكوراتورس` | `graphene_directives.schema.Schema.add_non_field_decorators` | دالة |
| `جرافين_ديريكتيفيس_ستشيما_ستشيما_جلب_ديريكتيفيس_وسيد` | `graphene_directives.schema.Schema.get_directives_used` | دالة |
| `جرافين_ديريكتيفيس_ستشيما_ستشيما_فيلد_اسم_إلى_نوع_اتريبوت` | `graphene_directives.schema.Schema.field_name_to_type_attribute` | دالة |
| `جرافين_ديريكتيفيس_ستشيما_ستشيما_نوع_اتريبوت_إلى_فيلد_اسم` | `graphene_directives.schema.Schema.type_attribute_to_field_name` | دالة |
| `جرافين_ديريكتيفيس_كونستانتس_ديريكتيف_لوكاتيون` | `graphene_directives.constants.DirectiveLocation` | دالة |
| `جرافين_ديريكتيفيس_كونستانتس_ديريكتيف_لوكاتيون_إلى_جرافين_ديريكتيف_لوكاتيون` | `graphene_directives.constants.DirectiveLocation.to_graphene_directive_location` | دالة |
| `جرافين_ديريكتيفيس_مين_بويلد_ستشيما` | `graphene_directives.main.build_schema` | دالة |
| `جرافين_ديريكتيفيس_وتيلس_جلب_سينجل_فيلد_نوع` | `graphene_directives.utils.get_single_field_type` | دالة |
| `جرافين_ديريكتيفيس_وتيلس_جلب_فيلد_اتريبوت_قيمة` | `graphene_directives.utils.get_field_attribute_value` | دالة |
| `جرافين_ديريكتيفيس_وتيلس_جلب_نون_فيلد_اتريبوت_قيمة` | `graphene_directives.utils.get_non_field_attribute_value` | دالة |
| `جرافين_ديريكتيفيس_وتيلس_ضبط_اتريبوت_قيمة` | `graphene_directives.utils.set_attribute_value` | دالة |
| `جرافين_ديريكتيفيس_وتيلس_فيلد_اتريبوت_اسم` | `graphene_directives.utils.field_attribute_name` | دالة |
| `جرافين_ديريكتيفيس_وتيلس_نون_فيلد_اتريبوت_اسم` | `graphene_directives.utils.non_field_attribute_name` | دالة |
| `جرافين_ديريكتيفيس_وتيلس_يملك_فيلد_اتريبوت` | `graphene_directives.utils.has_field_attribute` | دالة |
| `جرافين_ديريكتيفيس_وتيلس_يملك_نون_فيلد_اتريبوت` | `graphene_directives.utils.has_non_field_attribute` | دالة |
| `جرافين_ديريكتيفيس_يكسيبتيونس_ديريكتيف_فاليداتيون_خطأ` | `graphene_directives.exceptions.DirectiveValidationError` | دالة |
| `جرافين_ديريكتيفيس_يكسيبتيونس_ديريكتيف_كوستوم_فاليداتيون_خطأ` | `graphene_directives.exceptions.DirectiveCustomValidationError` | دالة |
| `جرافين_ديريكتيفيس_يكسيبتيونس_ديريكتيف_ينفاليد_ارج_قيمة_نوع_خطأ` | `graphene_directives.exceptions.DirectiveInvalidArgValueTypeError` | دالة |
| `جرافين_ديريكتيفيس_يكسيبتيونس_ديريكتيف_ينفاليد_ارج_نوع_خطأ` | `graphene_directives.exceptions.DirectiveInvalidArgTypeError` | دالة |
| `جرافين_ديريكتيفيس_يكسيبتيونس_ديريكتيف_ينفاليد_نوع_خطأ` | `graphene_directives.exceptions.DirectiveInvalidTypeError` | دالة |
