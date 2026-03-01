from config import Config
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from consulta_fii import consultar_fii
from telegram.ext import MessageHandler, filters

TOKEN = Config.TELEGRAM_TOKEN

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 Bot de Mercado\n\n"
        "Use:\n"
        "/fii TICKER\n\n"
        "Exemplo:\n"
        "/fii MXRF11"
    )

async def fii(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        if not context.args:
            await update.message.reply_text("Use: /fii TICKER")
            return

        ticker = context.args[0]

        await update.message.reply_text("🔎 Consultando mercado...")

        resposta = consultar_fii(ticker)

        await update.message.reply_text(resposta)

    except Exception:
        await update.message.reply_text("❌ Erro interno no bot.")

async def comando_invalido(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "❌ Comando inválido.\n\nUse:\n/fii TICKER"
    )

def iniciar_bot():
    Config.validar()

    app = ApplicationBuilder().token(Config.TELEGRAM_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("fii", fii))

    # 🔴 Captura qualquer texto que NÃO seja comando
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, comando_invalido))

    print("Bot iniciado...")
    app.run_polling()

