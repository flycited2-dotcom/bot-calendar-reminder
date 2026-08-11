# ==============================================
# config.example.py — шаблон настроек Calendar Bot
# Скопируй в config.py и заполни значения. config.py не коммитится.
# ==============================================

# Telegram
TELEGRAM_TOKEN = "PASTE_BOT_TOKEN_HERE"
TELEGRAM_CHAT_ID = "PASTE_ALLOWED_CHAT_ID_HERE"

# Gmail / почта (пустая строка отключает email-уведомления)
YOUR_EMAIL = ""

# Google API scopes
SCOPES = [
    "https://www.googleapis.com/auth/calendar",
    "https://www.googleapis.com/auth/gmail.send",
    "https://www.googleapis.com/auth/drive.file",
]

REMINDER_MINUTES = [60, 15]
SCHEDULER_INTERVAL = 60
TIMEZONE = "Europe/Moscow"

# Service Account подходит для Calendar/Drive, если ресурсы выданы ему в доступ.
# Для личного Gmail-уведомления остаётся OAuth или нужна делегация Workspace.
SERVICE_ACCOUNT_FILE = "/root/calbot/service_account.json"
CREDENTIALS_FILE = "/root/calbot/credentials.json"
TOKEN_FILE = "/root/calbot/token.json"

CALENDAR_ID = "primary"
TEMP_DIR = "/root/calbot/tmp"
BOT_LOG = "/root/calbot/bot.log"
SCHEDULER_LOG = "/root/calbot/scheduler.log"
