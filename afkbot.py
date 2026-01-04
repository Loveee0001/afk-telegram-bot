from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
import time

afk_users = {}

# /afk command
async def afk(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    reason = "AFK"

    if context.args:
        reason = " ".join(context.args)

    afk_users[user.id] = {
        "name": user.full_name,
        "time": time.time(),
        "reason": reason
    }

    await update.message.reply_text(
        f"{user.full_name} is afk now\nReason : {reason}"
    )

# check messages
async def check_afk(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message

    # user comes back
    if msg.from_user.id in afk_users:
        data = afk_users.pop(msg.from_user.id)
        duration = int(time.time() - data["time"])
        mins = duration // 60
        secs = duration % 60

        await msg.reply_text(
            f"{data['name']} is back now and was afk for {mins}m {secs}s"
        )

    # mention afk user
    if msg.entities:
        for entity in msg.entities:
            if entity.type in ["mention", "text_mention"]:
                for uid, data in afk_users.items():
                    duration = int(time.time() - data["time"])
                    mins = duration // 60
                    secs = duration % 60

                    await msg.reply_text(
                        f"{data['name']} is afk\nSince : {mins}m {secs}s\nReason : {data['reason']}"
                    )
                    break

# start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("AFK bot is running ✅")

# BOT APP
app = ApplicationBuilder().token(
    "8272800394:AAEsIiIO5JfIy1uaRrRqyUzKMBVDRVLr7IQ"
).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("afk", afk))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, check_afk))

app.run_polling()

