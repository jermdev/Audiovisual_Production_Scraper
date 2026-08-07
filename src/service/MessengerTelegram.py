from src.model.Messenger.Messenger import Messenger
from src.client.TelegramClient import TelegramClient

class MessengerTelegram(Messenger):
    def __init__(self, TELEGRAM_BOT_TOKEN: str, TELEGRAM_CHAT_ID: str):
        self._bot_token = TELEGRAM_BOT_TOKEN
        self._chat_id = TELEGRAM_CHAT_ID

    async def send_message(self, message: str):
        client = TelegramClient(self._bot_token, self._chat_id)
        return await client.send_message(message)
        