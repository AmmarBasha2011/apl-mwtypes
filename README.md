Last updated: 2026-12-07

# مكتبة mwtypes للغة APL

مكتبة mwtypes للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mwtypes`.

## التثبيت

```
عمار مكتبة تحميل mwtypes
```

أو من داخل مشروعك:

```apl
استورد mwtypes
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mwtypes`، فلازم تكون متسطبة:

```
pip install mwtypes
```

## الكلمات اللي بتضيفها

**58 عنصراً عربياً** (الدوال: 56، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `موتيبيس_باج_باج` | `mwtypes.page.Page` | دالة |
| `موتيبيس_باج_باج_ينيتياليز` | `mwtypes.page.Page.initialize` | دالة |
| `موتيبيس_تيميستامب_تيميستامب` | `mwtypes.timestamp.Timestamp` | دالة |
| `موتيبيس_تيميستامب_تيميستامب_إلى_جسون` | `mwtypes.timestamp.Timestamp.to_json` | دالة |
| `موتيبيس_تيميستامب_تيميستامب_ستربتيم` | `mwtypes.timestamp.Timestamp.strptime` | دالة |
| `موتيبيس_تيميستامب_تيميستامب_سترفتيم` | `mwtypes.timestamp.Timestamp.strftime` | دالة |
| `موتيبيس_تيميستامب_تيميستامب_شورت_فورمات` | `mwtypes.timestamp.Timestamp.short_format` | دالة |
| `موتيبيس_تيميستامب_تيميستامب_فروم_تاريخ_ووقت` | `mwtypes.timestamp.Timestamp.from_datetime` | دالة |
| `موتيبيس_تيميستامب_تيميستامب_فروم_جسون` | `mwtypes.timestamp.Timestamp.from_json` | دالة |
| `موتيبيس_تيميستامب_تيميستامب_فروم_نص` | `mwtypes.timestamp.Timestamp.from_string` | دالة |
| `موتيبيس_تيميستامب_تيميستامب_فروم_وقت_ستروكت` | `mwtypes.timestamp.Timestamp.from_time_struct` | دالة |
| `موتيبيس_تيميستامب_تيميستامب_فروم_ونيكس` | `mwtypes.timestamp.Timestamp.from_unix` | دالة |
| `موتيبيس_تيميستامب_تيميستامب_لونج_فورمات` | `mwtypes.timestamp.Timestamp.long_format` | دالة |
| `موتيبيس_تيميستامب_تيميستامب_ونيكس` | `mwtypes.timestamp.Timestamp.unix` | دالة |
| `موتيبيس_تيميستامب_تيميستامب_ينيتياليز` | `mwtypes.timestamp.Timestamp.initialize` | دالة |
| `موتيبيس_ريفيسيون_ديليتيد` | `mwtypes.revision.Deleted` | دالة |
| `موتيبيس_ريفيسيون_ديليتيد_فروم_صحيح` | `mwtypes.revision.Deleted.from_int` | دالة |
| `موتيبيس_ريفيسيون_ديليتيد_ينيتياليز` | `mwtypes.revision.Deleted.initialize` | دالة |
| `موتيبيس_ريفيسيون_ريفيسيون` | `mwtypes.revision.Revision` | دالة |
| `موتيبيس_ريفيسيون_ريفيسيون_ينيتياليز` | `mwtypes.revision.Revision.initialize` | دالة |
| `موتيبيس_سجل_عنصر_باج` | `mwtypes.log_item.Page` | دالة |
| `موتيبيس_سجل_عنصر_باج_ينيتياليز` | `mwtypes.log_item.Page.initialize` | دالة |
| `موتيبيس_سجل_عنصر_ديليتيد` | `mwtypes.log_item.Deleted` | دالة |
| `موتيبيس_سجل_عنصر_ديليتيد_فروم_صحيح` | `mwtypes.log_item.Deleted.from_int` | دالة |
| `موتيبيس_سجل_عنصر_ديليتيد_ينيتياليز` | `mwtypes.log_item.Deleted.initialize` | دالة |
| `موتيبيس_سجل_عنصر_سجل_عنصر` | `mwtypes.log_item.LogItem` | دالة |
| `موتيبيس_سجل_عنصر_سجل_عنصر_ينيتياليز` | `mwtypes.log_item.LogItem.initialize` | دالة |
| `موتيبيس_سلوتس_سلوتس` | `mwtypes.slots.Slots` | دالة |
| `موتيبيس_سلوتس_سلوتس_جلب` | `mwtypes.slots.Slots.get` | دالة |
| `موتيبيس_سلوتس_سلوتس_ينيتياليز` | `mwtypes.slots.Slots.initialize` | دالة |
| `موتيبيس_سلوتس_كونتينت` | `mwtypes.slots.Content` | دالة |
| `موتيبيس_سلوتس_كونتينت_ينيتياليز` | `mwtypes.slots.Content.initialize` | دالة |
| `موتيبيس_فيليس_ب_7_ز_ريدير` | `mwtypes.files.p7z.reader` | دالة |
| `موتيبيس_فيليس_فونكتيونس_اوتبوت_دير_مسار` | `mwtypes.files.functions.output_dir_path` | دالة |
| `موتيبيس_فيليس_فونكتيونس_بلين_ريدير` | `mwtypes.files.functions.plain_reader` | دالة |
| `موتيبيس_فيليس_فونكتيونس_بلين_وريتير` | `mwtypes.files.functions.plain_writer` | دالة |
| `موتيبيس_فيليس_فونكتيونس_ريدير` | `mwtypes.files.functions.reader` | دالة |
| `موتيبيس_فيليس_فونكتيونس_كونكات` | `mwtypes.files.functions.concat` | دالة |
| `موتيبيس_فيليس_فونكتيونس_كونكاتيناتينج_نص_ريدير` | `mwtypes.files.functions.ConcatinatingTextReader` | دالة |
| `موتيبيس_فيليس_فونكتيونس_كونكاتيناتينج_نص_ريدير_اقرأ` | `mwtypes.files.functions.ConcatinatingTextReader.read` | دالة |
| `موتيبيس_فيليس_فونكتيونس_كونكاتيناتينج_نص_ريدير_ريدلين` | `mwtypes.files.functions.ConcatinatingTextReader.readline` | دالة |
| `موتيبيس_فيليس_فونكتيونس_نورماليز_دير` | `mwtypes.files.functions.normalize_dir` | دالة |
| `موتيبيس_فيليس_فونكتيونس_نورماليز_مسار` | `mwtypes.files.functions.normalize_path` | دالة |
| `موتيبيس_فيليس_فونكتيونس_وريتير` | `mwtypes.files.functions.writer` | دالة |
| `موتيبيس_فيليس_فونكتيونس_يكستراكت_يكستينسيون` | `mwtypes.files.functions.extract_extension` | دالة |
| `موتيبيس_ناميسباك_ناميسباك` | `mwtypes.namespace.Namespace` | دالة |
| `موتيبيس_ناميسباك_ناميسباك_ينيتياليز` | `mwtypes.namespace.Namespace.initialize` | دالة |
| `موتيبيس_نص_نوع_نص_نوع` | `mwtypes.string_type.StringType` | دالة |
| `موتيبيس_نص_نوع_نص_نوع_إلى_جسون` | `mwtypes.string_type.StringType.to_json` | دالة |
| `موتيبيس_نص_نوع_نص_نوع_فروم_جسون` | `mwtypes.string_type.StringType.from_json` | دالة |
| `موتيبيس_وبلود_وبلود` | `mwtypes.upload.Upload` | دالة |
| `موتيبيس_وبلود_وبلود_ينيتياليز` | `mwtypes.upload.Upload.initialize` | دالة |
| `موتيبيس_وتيل_لاشيء_ور` | `mwtypes.util.none_or` | دالة |
| `موتيبيس_وسير_وسير` | `mwtypes.user.User` | دالة |
| `موتيبيس_وسير_وسير_ينيتياليز` | `mwtypes.user.User.initialize` | دالة |
| `موتيبيس_يرورس_ملف_نوع_خطأ` | `mwtypes.errors.FileTypeError` | دالة |
| `موتيبيس_تيميستامب_LONG_MW_TIME_نص` | `mwtypes.timestamp.LONG_MW_TIME_STRING` | ثابت |
| `موتيبيس_تيميستامب_SHORT_MW_TIME_نص` | `mwtypes.timestamp.SHORT_MW_TIME_STRING` | ثابت |
