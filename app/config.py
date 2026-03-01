import os
from dotenv import load_dotenv

# Carrega variáveis do .env
load_dotenv()

class Config:
    TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
    BRAPI_API_KEY = os.getenv("BRAPI_API_KEY")

    @staticmethod
    def validar():
        if not Config.TELEGRAM_TOKEN:
            raise ValueError("TELEGRAM_TOKEN não configurado no .env")

        if not Config.BRAPI_API_KEY:
            raise ValueError("BRAPI_API_KEY não configurado no .env")