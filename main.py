from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

BOT_TOKEN = "8569853885:AAEsU1TR2Yy3OT9cRAL1OFc7vrEUGk3UY6A"

active_users = []

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id

    await update.message.reply_text(
        f"Welcome to Miss Bee AI Bot 🤖\n\n"
        f"Your ID: {user_id}\n\n"
        f"Commands:\n"
        f"/plans - View plans\n"
        f"/check - Check access"
    )

async def plans(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "💎 SUBSCRIPTION PLANS\n\n"
        "1 Day - ₱49\n"
        "7 Days - ₱199\n"
        "30 Days - ₱499\n\n"
        "Send payment screenshot after paying."
    )

async def check(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id

    if user_id in active_users:
        await update.message.reply_text("✅ You are ACTIVE.")
    else:
        await update.message.reply_text("❌ You are NOT ACTIVE.")

async def activate(update: Update, context: ContextTypes.DEFAULT_TYPE):
    admin_id = update.message.from_user.id

    if admin_id != 8693085941:
        await update.message.reply_text("❌ Not allowed.")
        return

    try:
        user_id = int(context.args[0])
    except:
        await update.message.reply_text("Use: /activate USER_ID")
        return

    active_users.append(user_id)

    await update.message.reply_text(f"✅ Activated {user_id}")

async def message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id

    if user_id not in active_users:
        await update.message.reply_text(
            "🔒 Subscribe first.\nType /plans"
        )
        return

    await update.message.reply_text(
        "🤖 AI reply sample:\n\n"
        "HOOK:\nGirl, ang ganda nito 😍"
    )

app = ApplicationBuilder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("plans", plans))
app.add_handler(CommandHandler("check", check))
app.add_handler(CommandHandler("activate", activate))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, message))

app.run_polling()
