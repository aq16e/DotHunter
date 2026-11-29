"""
DotHunter — Telegram username idea generator for TikTok.

This bot generates candidate usernames only. It does not scrape TikTok,
probe private endpoints, bypass rate limits, or claim that a username is
available. Verify candidates manually in TikTok's official app/site.
"""

import os
import random
import re
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

# Safe, simple word banks used to build username ideas.
WORDS_A = [
    "nova", "pixel", "vibe", "cloud", "ghost", "luna", "neo",
    "rapid", "echo", "zen", "drift", "frost", "wave", "orbit",
]
WORDS_B = [
    "x", "hub", "zone", "daily", "clips", "verse", "mode",
    "spark", "byte", "live", "core", "storm", "loop", "fx",
]


def valid_candidate(value: str) -> bool:
    """Basic TikTok-style username syntax check (not an availability check)."""
    return (
        2 <= len(value) <= 24
        and re.fullmatch(r"[A-Za-z0-9._]+", value) is not None
        and not value.endswith(".")
        and ".." not in value
    )


def generate_candidates(count: int = 10, min_len: int = 4, max_len: int = 16):
    results = set()
    attempts = 0

    while len(results) < count and attempts < count * 100:
        attempts += 1
        a = random.choice(WORDS_A)
        b = random.choice(WORDS_B)
        style = random.randrange(5)

        if style == 0:
            candidate = a + b
        elif style == 1:
            candidate = a + str(random.randint(1, 999))
        elif style == 2:
            candidate = a + "_" + b
        elif style == 3:
            candidate = a + "." + b
        else:
            candidate = random.choice(WORDS_A) + str(random.randint(10, 99))

        if min_len <= len(candidate) <= max_len and valid_candidate(candidate):
            results.add(candidate)

    return sorted(results)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "⚡ DotHunter جاهز!\n\n"
        "استخدم /gen لتوليد 10 أفكار يوزرات.\n"
        "أو /gen 20 لتوليد 20 فكرة.\n"
        "ملاحظة: هذه اقتراحات فقط وليست فحصًا للتوفر. "
        "تحقق من اليوزر يدويًا داخل TikTok."
    )


async def gen(update: Update, context: ContextTypes.DEFAULT_TYPE):
    count = 10
    if context.args:
        try:
            count = int(context.args[0])
        except ValueError:
            await update.message.reply_text("اكتب العدد هكذا: /gen 20")
            return

    if not 1 <= count <= 30:
        await update.message.reply_text("اختر عددًا من 1 إلى 30.")
        return

    candidates = generate_candidates(count=count)
    if not candidates:
        await update.message.reply_text("ما طلعت اقتراحات كافية. جرّب مرة ثانية.")
        return

    numbered = "\n".join(f"{i}. @{name}" for i, name in enumerate(candidates, 1))
    await update.message.reply_text(
        f"🎯 اقتراحات DotHunter ({len(candidates)}):\n\n{numbered}\n\n"
        "تحقق من التوفر يدويًا عبر TikTok الرسمي."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "الأوامر:\n"
        "/start — تشغيل البوت\n"
        "/gen — توليد 10 يوزرات مقترحة\n"
        "/gen 20 — توليد 20 يوزرًا مقترحًا\n"
        "/help — المساعدة\n\n"
        "البوت لا يفحص حسابات TikTok آليًا ولا يضمن التوفر."
    )


def main():
    if not TOKEN:
        raise RuntimeError(
            "Set TELEGRAM_BOT_TOKEN in your environment before starting the bot."
        )

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("gen", gen))
    app.add_handler(CommandHandler("help", help_command))
    print("DotHunter is starting...")
    render_url = os.getenv("RENDER_EXTERNAL_URL")
    if render_url:
        port = int(os.getenv("PORT", "10000"))
        webhook_path = TOKEN
        app.run_webhook(
            listen="0.0.0.0",
            port=port,
            url_path=webhook_path,
            webhook_url=f"{render_url.rstrip('/')}/{webhook_path}",
            drop_pending_updates=True,
        )
    else:
        app.run_polling()


if __name__ == "__main__":
    main()
