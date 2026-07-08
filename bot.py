from telegram import Update
from telegram.ext import Application, MessageHandler, ContextTypes, filters

TOKEN = "YOUR_BOT_TOKEN"

async def add_post_link(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.channel_post:
        post = update.channel_post
        chat = post.chat.username

        if chat:
            link = f"https://t.me/{chat}/{post.message_id}"
            await context.bot.send_message(
                chat_id=post.chat.id,
                text=f"🔗 Post Link:\n{link}"
            )

app = Application.builder().token(TOKEN).build()

app.add_handler(MessageHandler(filters.ALL, add_post_link))

app.run_polling()
