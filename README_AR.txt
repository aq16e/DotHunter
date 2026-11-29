DotHunter — نسخة Render

اعداد النشر:
- Build Command: pip install -r requirements.txt
- Start Command: python dothunter_bot.py
- Environment Variable:
  TELEGRAM_BOT_TOKEN = توكن BotFather

ارفع ملفات المجلد إلى GitHub ثم اربط المستودع في Render كـ Web Service.
عند تشغيله على Render يستخدم Webhook تلقائياً. محلياً يستخدم polling.

أوامر البوت في هذه النسخة:
/start
/gen
/gen 20
/help

لا تضع التوكن داخل GitHub أو ملف عام.
هذه الأداة تولّد اقتراحات فقط ولا تفحص توفر الأسماء على TikTok.
تنبيه: خدمة Render المجانية تتوقف بعد 15 دقيقة من عدم وصول طلبات،
وتفقد ملفاتها المحلية عند التوقف/إعادة التشغيل؛ لذلك قد تتأخر الاستجابة
الأولى وقد تضيع بيانات SQLite.
