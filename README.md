# Hopa Automation Scripts

أكواد Python عملية من **Hopa Automation** لأتمتة الشغل اليدوي المتكرر في Excel وبيانات المتاجر وفواتير PDF وتقارير المبيعات.

🌐 الموقع: https://hopa-automation.netlify.app
▶️ يوتيوب: https://www.youtube.com/@hopa.automation
📘 فيسبوك: https://www.facebook.com/hopa.automation/

## الأكواد الموجودة

| الملف | بيعمل إيه |
| --- | --- |
| `excel_cleaner.py` | تنظيف وترتيب ملفات Excel وCSV: إزالة التكرار وتوحيد التواريخ والأرقام. |
| `invoice_extractor.py` | استخراج بيانات فواتير PDF (رقم الفاتورة والتاريخ والإجمالي) وتحويلها لجدول منظم. |
| `product_csv_checker.py` | فحص ملفات منتجات المتاجر (Shopify / WooCommerce) قبل الاستيراد: SKU مكرر وأسعار وصور وبيانات ناقصة. |
| `sales_report.py` | تحليل بيانات المبيعات وعمل تقارير ملخصة جاهزة للمراجعة. |

## التشغيل

```bash
pip install pandas openpyxl
python excel_cleaner.py
```

شغّل أي سكربت بنفس الطريقة، وعدّل اسم ملف الإدخال حسب ملفك. جرّب الأول على نسخة من ملفك أو على بيانات عينة صغيرة.

## محتاج أتمتة لشغلك؟

لو عندك ملفات Excel أو فواتير أو بيانات متجر بتاخد وقت يدوي كل مرة، ابعتلنا عينة صغيرة من خلال الموقع وهنقولك النطاق والسعر والمدة بالظبط قبل ما تطلب:
https://hopa-automation.netlify.app
