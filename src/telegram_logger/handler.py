from loguru import logger
import requests


class TelegramSink:
    """
    A custom Loguru sink that sends log messages to a Telegram chat.
    """

    def __init__(self, bot_token: str, chat_id: str, levels=None, project_name: str = None):
        """
        Initialize the Telegram sink.

        :param bot_token: The API token for your Telegram bot.
        :param chat_id: The unique identifier for the target chat.
        :param levels: A list of logging levels to forward (defaults to ERROR and CRITICAL).
        :param project_name: Optional name of the project to include in the message prefix.
        """
        self.bot_token = bot_token
        self.chat_id = chat_id
        self.levels = levels or ["ERROR", "CRITICAL", ]
        self.project_name = project_name

    def __call__(self, message):
        """
        Process the log message and send it to Telegram if it matches the required level.
        """
        record = message.record
        if record["level"].name in self.levels:
            prefix = f"[{self.project_name}] " if self.project_name else ""
            text = f"{prefix}[{record['level'].name}] {record['message']}"
            url = f"https://api.telegram.org/bot{self.bot_token}/sendMessage"
            requests.post(url, data={"chat_id": self.chat_id, "text": text})


def setup_telegram_logger(bot_token: str, chat_id: str, levels=None, project_name: str = None):
    """
    Configure Loguru to use the TelegramSink for notification alerts.

    :param bot_token: The API token for your Telegram bot.
    :param chat_id: The unique identifier for the target chat.
    :param levels: A list of logging levels to forward.
    :param project_name: Optional name of the project to include in notifications.
    :return: The configured Loguru logger instance.
    """
    sink = TelegramSink(bot_token, chat_id, levels, project_name)
    logger.add(sink)
    return logger
