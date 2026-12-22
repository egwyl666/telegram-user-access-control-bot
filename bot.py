import os

import telebot

TOKEN = os.environ.get('BOT_TOKEN', '')
if not TOKEN:
    raise SystemExit("Set the BOT_TOKEN environment variable (token from @BotFather)")

# Telegram user IDs allowed to manage the lists, comma-separated: ADMIN_IDS=123,456
try:
    ADMIN_IDS = {int(x) for x in os.environ.get('ADMIN_IDS', '').split(',') if x.strip()}
except ValueError:
    raise SystemExit("ADMIN_IDS must be numeric Telegram user IDs separated by commas")
if not ADMIN_IDS:
    print("Warning: ADMIN_IDS is not set, admin commands are disabled for everyone")

bot = telebot.TeleBot(TOKEN)
