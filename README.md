# أكاديمية التدريب البلدي · Municipal Training Academy

نموذج واجهات تفاعلي توضيحي لمنصة أكاديمية التدريب البلدي في بلدية مدينة العين. كل الأسماء والأرقام فيه بيانات تجريبية.

Interactive, illustrative UI prototype of the Municipal Training Academy platform for Al Ain City Municipality. All names and figures are sample data.

**منصة موظفي البلدية · Staff platform:** https://itb14.github.io/municipal-training-academy/

**بوابة معاهد التدريب (مستقلة) · Training institutes portal (standalone):** https://itb14.github.io/municipal-training-academy/institutes/

## المحتويات · Contents
| المسار · Path | الوصف · Description |
|---|---|
| `index.html` | منصة موظفي البلدية في ملف واحد · Municipality staff platform, self-contained |
| `institutes/index.html` | بوابة معاهد التدريب المستقلة · Standalone training institutes portal |
| `source/src.html` | الملف المصدري قبل دمج الشعارات · Editable source (logo placeholders) |
| `source/build.py` | يُخرج التطبيقين من المصدر والشعارات · Builds both apps from the source and logos |
| `assets/` | شعارات الأكاديمية والبلدية · Academy and municipality logos |

## التحديث · Updating
```
cd source
python3 build.py   # writes ../index.html and ../institutes/index.html
```
ثم ارفع التغييرات إلى الفرع `main`، ويتحدّث الرابط تلقائيًا خلال دقائق.
Commit and push to `main`; GitHub Pages republishes within a few minutes.


## طلب الالتحاق بالتدريب العملي (رابط منفصل)
https://itb14.github.io/municipal-training-academy/practical/

المصدر: `source/practical_src.html`


## مجندو الخدمة البديلة (رابط منفصل)
https://itb14.github.io/municipal-training-academy/recruits/

المصدر: `source/recruits_src.html` · البناء: `python3 source/build_recruits.py`
