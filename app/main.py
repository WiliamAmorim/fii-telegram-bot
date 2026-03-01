from telegram_bot import iniciar_bot

from logging_config import setup_logging
import logging

setup_logging()
logger = logging.getLogger(__name__)

if __name__ == "__main__":
    iniciar_bot()
