from loguru import logger
import requests


class TelegramSink:
    def __init__(self, bot_token: str, chat_id: str, levels=None, project_name: str = None):
        self.bot_token = bot_token
        self.chat_id = chat_id
        self.levels = levels or ["ERROR", "CRITICAL", ]
        self.project_name = project_name

    def __call__(self, message):
        record = message.record
        if record["level"].name in self.levels:
            prefix = f"[{self.project_name}] " if self.project_name else ""
            text = f"{prefix}[{record['level'].name}] {record['message']}"
            url = f"https://api.telegram.org/bot{self.bot_token}/sendMessage"
            requests.post(url, data={"chat_id": self.chat_id, "text": text})


def setup_telegram_logger(bot_token: str, chat_id: str, levels=None, project_name: str = None):
    sink = TelegramSink(bot_token, chat_id, levels, project_name)
    logger.add(sink)
    return logger
