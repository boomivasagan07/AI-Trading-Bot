import requests
from config.config import settings


class TelegramNotifier:

    def send_message(self, message):

        if not settings.TELEGRAM_BOT_TOKEN or not settings.TELEGRAM_CHAT_ID:
            print("Telegram is not configured.")
            return

        url = f"https://api.telegram.org/bot{settings.TELEGRAM_BOT_TOKEN}/sendMessage"

        data = {
            "chat_id": settings.TELEGRAM_CHAT_ID,
            "text": message
        }

        response = requests.post(url, data=data)

        if response.status_code == 200:
            print("Telegram message sent successfully!")
        else:
            print("Failed to send message.")
            print(response.text)