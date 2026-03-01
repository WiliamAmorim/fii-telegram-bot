import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

# Caminho da raiz do projeto
BASE_DIR = Path(__file__).resolve().parent.parent
LOG_FILE = BASE_DIR / "fii_bot.log"


def setup_logging():
    logger = logging.getLogger()
    logger.setLevel(logging.INFO)

    # Formato do log
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    # Arquivo com rotação (evita crescer infinito)
    file_handler = RotatingFileHandler(
        LOG_FILE,
        maxBytes=1_000_000,  # 1MB
        backupCount=3,
        encoding="utf-8"
    )

    file_handler.setFormatter(formatter)

    # Evita duplicação
    if not logger.handlers:
        logger.addHandler(file_handler)