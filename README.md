# أكاديمية التدريب البلدي · Municipal Training Academy

نموذج واجهات تفاعلي توضيحي لمنصة أكاديمية التدريب البلدي في بلدية مدينة العين. كل الأسماء والأرقام فيه بيانات تجريبية.

Interactive, illustrative UI prototype of the Municipal Training Academy platform for Al Ain City Municipality. All names and figures are sample data.

**الرابط · Live link:** https://itb14.github.io/municipal-training-academy/

## المحتويات · Contents
| المسار · Path | الوصف · Description |
|---|---|
| `index.html` | المنصة كاملة في ملف واحد · The complete platform in one self-contained file |
| `source/src.html` | الملف المصدري قبل دمج الشعارات · Editable source (logo placeholders) |
| `source/build.py` | يدمج الشعارات في المصدر ويُخرج `index.html` · Builds `index.html` from the source and logos |
| `assets/` | شعارات الأكاديمية والبلدية · Academy and municipality logos |

## التحديث · Updating
```
cd source
python3 build.py   # writes ../index.html
```
ثم ارفع التغييرات إلى الفرع `main`، ويتحدّث الرابط تلقائيًا خلال دقائق.
Commit and push to `main`; GitHub Pages republishes within a few minutes.
