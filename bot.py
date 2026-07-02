import os
import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

BOT_TOKEN=os.getenv("BOT_TOKEN")
OPENROUTER_API_KEY=os.getenv("OPENROUTER_API_KEY")

async def start(update:Update,context:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Welcome! I'm UOS Dentistry AI Assistant.")

async def ask_ai(update:Update,context:ContextTypes.DEFAULT_TYPE):
    try:
        r=requests.post("https://openrouter.ai/api/v1/chat/completions",
        headers={"Authorization":f"Bearer {OPENROUTER_API_KEY}","Content-Type":"application/json"},
        json={"model":"mistralai/mistral-7b-instruct:free","messages":[{"role":"user","content":update.message.text}]},timeout=60)
        await update.message.reply_text(r.json()["choices"][0]["message"]["content"])
    except:
        await update.message.reply_text("Sorry, please try again later.")

app=ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(CommandHandler("start",start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND,ask_ai))
app.run_polling()
