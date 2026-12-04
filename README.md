# مكتبة tablib للغة APL

مكتبة tablib للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `tablib`.

## التثبيت

```
عمار مكتبة تحميل tablib
```

أو من داخل مشروعك:

```apl
استورد tablib
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `tablib`، فلازم تكون متسطبة:

```
pip install tablib
```

## الكلمات اللي بتضيفها

**91 عنصراً عربياً** (الدوال: 91، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تابليب_فورماتس_حمّل_فورمات_كلاس` | `tablib.formats.load_format_class` | دالة |
| `تابليب_فورماتس_ريجيستري` | `tablib.formats.Registry` | دالة |
| `تابليب_فورماتس_ريجيستري_جلب_فورمات` | `tablib.formats.Registry.get_format` | دالة |
| `تابليب_فورماتس_ريجيستري_ريجيستير` | `tablib.formats.Registry.register` | دالة |
| `تابليب_فورماتس_ريجيستري_ريجيستير_بويلتينس` | `tablib.formats.Registry.register_builtins` | دالة |
| `تابليب_فورماتس_ريجيستري_فورماتس` | `tablib.formats.Registry.formats` | دالة |
| `تابليب_فورماتس_فورمات_ديسكريبتور_أساس` | `tablib.formats.FormatDescriptorBase` | دالة |
| `تابليب_فورماتس_فورمات_ديسكريبتور_أساس_ينسور_فورمات_لوديد` | `tablib.formats.FormatDescriptorBase.ensure_format_loaded` | دالة |
| `تابليب_فورماتس_يمبورت_يكسبورت_بوك_ديسكريبتور` | `tablib.formats.ImportExportBookDescriptor` | دالة |
| `تابليب_فورماتس_يمبورت_يكسبورت_ضبط_ديسكريبتور` | `tablib.formats.ImportExportSetDescriptor` | دالة |
| `تابليب_كور_داتابوك` | `tablib.core.Databook` | دالة |
| `تابليب_كور_داتابوك_أضف_شيت` | `tablib.core.Databook.add_sheet` | دالة |
| `تابليب_كور_داتابوك_حمّل` | `tablib.core.Databook.load` | دالة |
| `تابليب_كور_داتابوك_شيتس` | `tablib.core.Databook.sheets` | دالة |
| `تابليب_كور_داتابوك_ويب` | `tablib.core.Databook.wipe` | دالة |
| `تابليب_كور_داتابوك_يكسبورت` | `tablib.core.Databook.export` | دالة |
| `تابليب_كور_داتاسيت` | `tablib.core.Dataset` | دالة |
| `تابليب_كور_داتاسيت_أدرج` | `tablib.core.Dataset.insert` | دالة |
| `تابليب_كور_داتاسيت_أدرج_سيباراتور` | `tablib.core.Dataset.insert_separator` | دالة |
| `تابليب_كور_داتاسيت_أدرج_كول` | `tablib.core.Dataset.insert_col` | دالة |
| `تابليب_كور_داتاسيت_أضف_فورماتير` | `tablib.core.Dataset.add_formatter` | دالة |
| `تابليب_كور_داتاسيت_ألحق` | `tablib.core.Dataset.append` | دالة |
| `تابليب_كور_داتاسيت_ألحق_سيباراتور` | `tablib.core.Dataset.append_separator` | دالة |
| `تابليب_كور_داتاسيت_ألحق_كول` | `tablib.core.Dataset.append_col` | دالة |
| `تابليب_كور_داتاسيت_احذف_دوبليكاتيس` | `tablib.core.Dataset.remove_duplicates` | دالة |
| `تابليب_كور_داتاسيت_اسحب` | `tablib.core.Dataset.pop` | دالة |
| `تابليب_كور_داتاسيت_بدّل` | `tablib.core.Dataset.transpose` | دالة |
| `تابليب_كور_داتاسيت_جلب` | `tablib.core.Dataset.get` | دالة |
| `تابليب_كور_داتاسيت_جلب_تسف` | `tablib.core.Dataset.get_tsv` | دالة |
| `تابليب_كور_داتاسيت_جلب_جسون` | `tablib.core.Dataset.get_json` | دالة |
| `تابليب_كور_داتاسيت_جلب_جيرا` | `tablib.core.Dataset.get_jira` | دالة |
| `تابليب_كور_داتاسيت_جلب_دبف` | `tablib.core.Dataset.get_dbf` | دالة |
| `تابليب_كور_داتاسيت_جلب_دف` | `tablib.core.Dataset.get_df` | دالة |
| `تابليب_كور_داتاسيت_جلب_رست` | `tablib.core.Dataset.get_rst` | دالة |
| `تابليب_كور_داتاسيت_جلب_سقل` | `tablib.core.Dataset.get_sql` | دالة |
| `تابليب_كور_داتاسيت_جلب_كسف` | `tablib.core.Dataset.get_csv` | دالة |
| `تابليب_كور_داتاسيت_جلب_كسلس` | `tablib.core.Dataset.get_xls` | دالة |
| `تابليب_كور_داتاسيت_جلب_كسلسكس` | `tablib.core.Dataset.get_xlsx` | دالة |
| `تابليب_كور_داتاسيت_جلب_كلي` | `tablib.core.Dataset.get_cli` | دالة |
| `تابليب_كور_داتاسيت_جلب_كول` | `tablib.core.Dataset.get_col` | دالة |
| `تابليب_كور_داتاسيت_جلب_لاتيكس` | `tablib.core.Dataset.get_latex` | دالة |
| `تابليب_كور_داتاسيت_جلب_هتمل` | `tablib.core.Dataset.get_html` | دالة |
| `تابليب_كور_داتاسيت_جلب_ودس` | `tablib.core.Dataset.get_ods` | دالة |
| `تابليب_كور_داتاسيت_جلب_يامل` | `tablib.core.Dataset.get_yaml` | دالة |
| `تابليب_كور_داتاسيت_حمّل` | `tablib.core.Dataset.load` | دالة |
| `تابليب_كور_داتاسيت_ربوب` | `tablib.core.Dataset.rpop` | دالة |
| `تابليب_كور_داتاسيت_ربوش` | `tablib.core.Dataset.rpush` | دالة |
| `تابليب_كور_داتاسيت_ربوش_كول` | `tablib.core.Dataset.rpush_col` | دالة |
| `تابليب_كور_داتاسيت_رتّب` | `tablib.core.Dataset.sort` | دالة |
| `تابليب_كور_داتاسيت_ستاك` | `tablib.core.Dataset.stack` | دالة |
| `تابليب_كور_داتاسيت_ستاك_كولس` | `tablib.core.Dataset.stack_cols` | دالة |
| `تابليب_كور_داتاسيت_سوبسيت` | `tablib.core.Dataset.subset` | دالة |
| `تابليب_كور_داتاسيت_صفّي` | `tablib.core.Dataset.filter` | دالة |
| `تابليب_كور_داتاسيت_ضبط_تسف` | `tablib.core.Dataset.set_tsv` | دالة |
| `تابليب_كور_داتاسيت_ضبط_جسون` | `tablib.core.Dataset.set_json` | دالة |
| `تابليب_كور_داتاسيت_ضبط_جيرا` | `tablib.core.Dataset.set_jira` | دالة |
| `تابليب_كور_داتاسيت_ضبط_دبف` | `tablib.core.Dataset.set_dbf` | دالة |
| `تابليب_كور_داتاسيت_ضبط_دف` | `tablib.core.Dataset.set_df` | دالة |
| `تابليب_كور_داتاسيت_ضبط_رست` | `tablib.core.Dataset.set_rst` | دالة |
| `تابليب_كور_داتاسيت_ضبط_سقل` | `tablib.core.Dataset.set_sql` | دالة |
| `تابليب_كور_داتاسيت_ضبط_كسف` | `tablib.core.Dataset.set_csv` | دالة |
| `تابليب_كور_داتاسيت_ضبط_كسلس` | `tablib.core.Dataset.set_xls` | دالة |
| `تابليب_كور_داتاسيت_ضبط_كسلسكس` | `tablib.core.Dataset.set_xlsx` | دالة |
| `تابليب_كور_داتاسيت_ضبط_كلي` | `tablib.core.Dataset.set_cli` | دالة |
| `تابليب_كور_داتاسيت_ضبط_لاتيكس` | `tablib.core.Dataset.set_latex` | دالة |
| `تابليب_كور_داتاسيت_ضبط_هتمل` | `tablib.core.Dataset.set_html` | دالة |
| `تابليب_كور_داتاسيت_ضبط_ودس` | `tablib.core.Dataset.set_ods` | دالة |
| `تابليب_كور_داتاسيت_ضبط_يامل` | `tablib.core.Dataset.set_yaml` | دالة |
| `تابليب_كور_داتاسيت_لبوب` | `tablib.core.Dataset.lpop` | دالة |
| `تابليب_كور_داتاسيت_لبوش` | `tablib.core.Dataset.lpush` | دالة |
| `تابليب_كور_داتاسيت_لبوش_كول` | `tablib.core.Dataset.lpush_col` | دالة |
| `تابليب_كور_داتاسيت_مدّد` | `tablib.core.Dataset.extend` | دالة |
| `تابليب_كور_داتاسيت_ويب` | `tablib.core.Dataset.wipe` | دالة |
| `تابليب_كور_داتاسيت_يكسبورت` | `tablib.core.Dataset.export` | دالة |
| `تابليب_كور_ديتيكت_فورمات` | `tablib.core.detect_format` | دالة |
| `تابليب_كور_رو` | `tablib.core.Row` | دالة |
| `تابليب_كور_رو_أدرج` | `tablib.core.Row.insert` | دالة |
| `تابليب_كور_رو_ألحق` | `tablib.core.Row.append` | دالة |
| `تابليب_كور_رو_انسخ` | `tablib.core.Row.copy` | دالة |
| `تابليب_كور_رو_ربوش` | `tablib.core.Row.rpush` | دالة |
| `تابليب_كور_رو_لبوش` | `tablib.core.Row.lpush` | دالة |
| `تابليب_كور_رو_يملك_تاج` | `tablib.core.Row.has_tag` | دالة |
| `تابليب_كور_يمبورت_بوك` | `tablib.core.import_book` | دالة |
| `تابليب_كور_يمبورت_ضبط` | `tablib.core.import_set` | دالة |
| `تابليب_وتيلس_نورماليز_ينبوت` | `tablib.utils.normalize_input` | دالة |
| `تابليب_يكسيبتيونس_تابليب_استثناء` | `tablib.exceptions.TablibException` | دالة |
| `تابليب_يكسيبتيونس_هيديرس_نيديد` | `tablib.exceptions.HeadersNeeded` | دالة |
| `تابليب_يكسيبتيونس_ونسوبورتيد_فورمات` | `tablib.exceptions.UnsupportedFormat` | دالة |
| `تابليب_يكسيبتيونس_ينفاليد_داتاسيت_فهرس` | `tablib.exceptions.InvalidDatasetIndex` | دالة |
| `تابليب_يكسيبتيونس_ينفاليد_داتاسيت_نوع` | `tablib.exceptions.InvalidDatasetType` | دالة |
| `تابليب_يكسيبتيونس_ينفاليد_ديمينسيونس` | `tablib.exceptions.InvalidDimensions` | دالة |
