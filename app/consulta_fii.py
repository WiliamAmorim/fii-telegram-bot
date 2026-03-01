import requests
from statistics import mean
from requests.exceptions import RequestException
from config import Config

import logging
logger = logging.getLogger(__name__)

API_KEY = Config.BRAPI_API_KEY


def formatar_real(valor: float) -> str:
    return f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def consultar_fii(ticker: str) -> str:
    try:
        ticker = ticker.upper().strip()

        if not ticker:
            logger.warning("Ticker vazio recebido.")
            return "❌ Ticker inválido."

        logger.info(f"Iniciando consulta para {ticker}")

        url = (
            f"https://brapi.dev/api/quote/"
            f"{ticker}?range=3mo&interval=1d&token={API_KEY}"
        )

        response = requests.get(url, timeout=10)

        if response.status_code == 404:
            logger.warning(f"Ticker não encontrado: {ticker}")
            return "❌ Ticker não encontrado."

        if response.status_code != 200:
            logger.error(
                f"Erro HTTP {response.status_code} ao consultar {ticker}"
            )
        
        response.raise_for_status()

        dados_json = response.json()

        if not dados_json.get("results"):
            logger.error(f"Nenhum resultado retornado para {ticker}")
            return "❌ Nenhum dado retornado pela API."

        dados = dados_json["results"][0]

        preco_atual = dados.get("regularMarketPrice")
        variacao = dados.get("regularMarketChangePercent")
        nome = dados.get("longName")
        historico = dados.get("historicalDataPrice")

        if not preco_atual:
            logger.warning(f"{ticker} sem negociação no momento.")
            return "⚠️ Ativo sem negociação no momento."

        if not historico:
            logger.error(f"Histórico indisponível para {ticker}")
            return "❌ Histórico indisponível."

        precos = [
            item["close"]
            for item in historico
            if item.get("close")
        ]

        precos_filtrados = [
            p for p in precos
            if p > preco_atual * 0.5
        ]

        if not precos_filtrados:
            logger.error(f"Erro ao processar histórico de {ticker}")
            return "❌ Erro ao processar histórico."

        min_3m = min(precos_filtrados)
        max_3m = max(precos_filtrados)
        media_3m = mean(precos_filtrados)

        logger.info(f"Consulta realizada com sucesso para {ticker}")

        mensagem = (
            f"📊 {ticker}\n"
            f"🏢 {nome}\n\n"
            f"💰 Preço: R$ {formatar_real(preco_atual)}\n"
            f"📈 Variação: {variacao:.2f}%\n\n"
            f"📉 Mín 3m: R$ {formatar_real(min_3m)}\n"
            f"📈 Máx 3m: R$ {formatar_real(max_3m)}\n"
            f"📊 Média 3m: R$ {formatar_real(media_3m)}"
        )

        return mensagem

    except RequestException as e:
        logger.exception(f"Erro de conexão ao consultar {ticker}: {e}")
        return "❌ Erro de conexão com a API."

    except ValueError as e:
        logger.exception(f"Erro ao processar dados de {ticker}: {e}")
        return "❌ Erro ao processar dados retornados."

    except Exception as e:
        logger.exception(f"Erro inesperado ao consultar {ticker}: {e}")
        return "❌ Erro inesperado no servidor."