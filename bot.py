import os
import re
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = os.getenv("TG_BOT_TOKEN")

def summarize(text: str, max_points: int = 7) -> str:
    text = re.sub(r"\s+", " ", text).strip()
    sentences = re.split(r"(?<=[.!؟])\s+", text)
    sentences = [s for s in sentences if s.strip()]

    picked = [sentences[0]] if sentences else []
    for s in sorted(sentences[1:], key=len, reverse=True):
        if len(picked) >= max_points:
            break
        picked.append(s)

    return "✅ ملخص:\n" + "\n".join(f"• {s}" for s in picked)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("هلا 👋 دزلي نص طويل وأنا ألخّصه.")

async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if len(text) < 60:
        await update.message.reply_text("النص قصير شوية.")
        return
    await update.message.reply_text(summarize(text))

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler
