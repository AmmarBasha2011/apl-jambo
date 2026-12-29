Last updated: 2026-12-07

# مكتبة jambo للغة APL

مكتبة jambo للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `jambo`.

## التثبيت

```
عمار مكتبة تحميل jambo
```

أو من داخل مشروعك:

```apl
استورد jambo
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `jambo`، فلازم تكون متسطبة:

```
pip install jambo
```

## الكلمات اللي بتضيفها

**38 عنصراً عربياً** (الدوال: 38، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جامبو_أنواع_جسون_ستشيما_نوع_JSON_ستشيما` | `jambo.types.json_schema_type.JSONSchema` | دالة |
| `جامبو_أنواع_نوع_بارسير_خيارات_نوع_بارسير_خيارات` | `jambo.types.type_parser_options.TypeParserOptions` | دالة |
| `جامبو_بارسير_اري_نوع_بارسير_اري_نوع_بارسير` | `jambo.parser.array_type_parser.ArrayTypeParser` | دالة |
| `جامبو_بارسير_اري_نوع_بارسير_اري_نوع_بارسير_فروم_بروبيرتيس_يمبل` | `jambo.parser.array_type_parser.ArrayTypeParser.from_properties_impl` | دالة |
| `جامبو_بارسير_الوف_نوع_بارسير_كل_من_نوع_بارسير` | `jambo.parser.allof_type_parser.AllOfTypeParser` | دالة |
| `جامبو_بارسير_الوف_نوع_بارسير_كل_من_نوع_بارسير_فروم_بروبيرتيس_يمبل` | `jambo.parser.allof_type_parser.AllOfTypeParser.from_properties_impl` | دالة |
| `جامبو_بارسير_الوف_نوع_بارسير_كل_من_نوع_بارسير_مابيد_نوع` | `jambo.parser.allof_type_parser.AllOfTypeParser.mapped_type` | دالة |
| `جامبو_بارسير_انيوف_نوع_بارسير_أي_من_نوع_بارسير` | `jambo.parser.anyof_type_parser.AnyOfTypeParser` | دالة |
| `جامبو_بارسير_انيوف_نوع_بارسير_أي_من_نوع_بارسير_فروم_بروبيرتيس_يمبل` | `jambo.parser.anyof_type_parser.AnyOfTypeParser.from_properties_impl` | دالة |
| `جامبو_بارسير_بولين_نوع_بارسير_بولين_نوع_بارسير` | `jambo.parser.boolean_type_parser.BooleanTypeParser` | دالة |
| `جامبو_بارسير_بولين_نوع_بارسير_بولين_نوع_بارسير_فروم_بروبيرتيس_يمبل` | `jambo.parser.boolean_type_parser.BooleanTypeParser.from_properties_impl` | دالة |
| `جامبو_بارسير_ريف_نوع_بارسير_ريف_نوع_بارسير` | `jambo.parser.ref_type_parser.RefTypeParser` | دالة |
| `جامبو_بارسير_ريف_نوع_بارسير_ريف_نوع_بارسير_فروم_بروبيرتيس_يمبل` | `jambo.parser.ref_type_parser.RefTypeParser.from_properties_impl` | دالة |
| `جامبو_بارسير_صحيح_نوع_بارسير_صحيح_نوع_بارسير` | `jambo.parser.int_type_parser.IntTypeParser` | دالة |
| `جامبو_بارسير_صحيح_نوع_بارسير_صحيح_نوع_بارسير_فروم_بروبيرتيس_يمبل` | `jambo.parser.int_type_parser.IntTypeParser.from_properties_impl` | دالة |
| `جامبو_بارسير_عشري_نوع_بارسير_عشري_نوع_بارسير` | `jambo.parser.float_type_parser.FloatTypeParser` | دالة |
| `جامبو_بارسير_عشري_نوع_بارسير_عشري_نوع_بارسير_فروم_بروبيرتيس_يمبل` | `jambo.parser.float_type_parser.FloatTypeParser.from_properties_impl` | دالة |
| `جامبو_بارسير_كونست_نوع_بارسير_كونست_نوع_بارسير` | `jambo.parser.const_type_parser.ConstTypeParser` | دالة |
| `جامبو_بارسير_كونست_نوع_بارسير_كونست_نوع_بارسير_فروم_بروبيرتيس_يمبل` | `jambo.parser.const_type_parser.ConstTypeParser.from_properties_impl` | دالة |
| `جامبو_بارسير_نص_نوع_بارسير_نص_نوع_بارسير` | `jambo.parser.string_type_parser.StringTypeParser` | دالة |
| `جامبو_بارسير_نص_نوع_بارسير_نص_نوع_بارسير_فروم_بروبيرتيس_يمبل` | `jambo.parser.string_type_parser.StringTypeParser.from_properties_impl` | دالة |
| `جامبو_بارسير_نول_نوع_بارسير_نول_نوع_بارسير` | `jambo.parser.null_type_parser.NullTypeParser` | دالة |
| `جامبو_بارسير_نول_نوع_بارسير_نول_نوع_بارسير_فروم_بروبيرتيس_يمبل` | `jambo.parser.null_type_parser.NullTypeParser.from_properties_impl` | دالة |
| `جامبو_بارسير_وبجيكت_نوع_بارسير_وبجيكت_نوع_بارسير` | `jambo.parser.object_type_parser.ObjectTypeParser` | دالة |
| `جامبو_بارسير_وبجيكت_نوع_بارسير_وبجيكت_نوع_بارسير_إلى_موديل` | `jambo.parser.object_type_parser.ObjectTypeParser.to_model` | دالة |
| `جامبو_بارسير_وبجيكت_نوع_بارسير_وبجيكت_نوع_بارسير_فروم_بروبيرتيس_يمبل` | `jambo.parser.object_type_parser.ObjectTypeParser.from_properties_impl` | دالة |
| `جامبو_بارسير_ونيوف_نوع_بارسير_واحد_من_نوع_بارسير` | `jambo.parser.oneof_type_parser.OneOfTypeParser` | دالة |
| `جامبو_بارسير_ونيوف_نوع_بارسير_واحد_من_نوع_بارسير_فروم_بروبيرتيس_يمبل` | `jambo.parser.oneof_type_parser.OneOfTypeParser.from_properties_impl` | دالة |
| `جامبو_بارسير_ينوم_نوع_بارسير_ينوم_نوع_بارسير` | `jambo.parser.enum_type_parser.EnumTypeParser` | دالة |
| `جامبو_بارسير_ينوم_نوع_بارسير_ينوم_نوع_بارسير_فروم_بروبيرتيس_يمبل` | `jambo.parser.enum_type_parser.EnumTypeParser.from_properties_impl` | دالة |
| `جامبو_ستشيما_كونفيرتير_ستشيما_كونفيرتير` | `jambo.schema_converter.SchemaConverter` | دالة |
| `جامبو_ستشيما_كونفيرتير_ستشيما_كونفيرتير_امسح_ريف_ذاكرة_مؤقتة` | `jambo.schema_converter.SchemaConverter.clear_ref_cache` | دالة |
| `جامبو_ستشيما_كونفيرتير_ستشيما_كونفيرتير_بويلد` | `jambo.schema_converter.SchemaConverter.build` | دالة |
| `جامبو_ستشيما_كونفيرتير_ستشيما_كونفيرتير_بويلد_ويث_ذاكرة_مؤقتة` | `jambo.schema_converter.SchemaConverter.build_with_cache` | دالة |
| `جامبو_ستشيما_كونفيرتير_ستشيما_كونفيرتير_جلب_مخزّن_ريف` | `jambo.schema_converter.SchemaConverter.get_cached_ref` | دالة |
| `جامبو_يكسيبتيونس_ونسوبورتيد_ستشيما_استثناء_ونسوبورتيد_ستشيما_استثناء` | `jambo.exceptions.unsupported_schema_exception.UnsupportedSchemaException` | دالة |
| `جامبو_يكسيبتيونس_ينتيرنال_اسيرتيون_استثناء_ينتيرنال_اسيرتيون_استثناء` | `jambo.exceptions.internal_assertion_exception.InternalAssertionException` | دالة |
| `جامبو_يكسيبتيونس_ينفاليد_ستشيما_استثناء_ينفاليد_ستشيما_استثناء` | `jambo.exceptions.invalid_schema_exception.InvalidSchemaException` | دالة |
