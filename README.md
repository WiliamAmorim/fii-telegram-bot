# 📊 FII Telegram Bot

[![Docker Hub](https://img.shields.io/badge/dockerhub-wiliamamorim%2Ffii--bot-blue?logo=docker)](https://hub.docker.com/r/wiliamamorim/fii-bot)
![Python](https://img.shields.io/badge/python-3.11-blue?logo=python)
![Status](https://img.shields.io/badge/status-active-success)
![License](https://img.shields.io/badge/license-MIT-green)

Bot do Telegram para consulta de Fundos Imobiliários (FIIs) utilizando a API da brapi.dev.

Projeto desenvolvido com foco em:

- Arquitetura modular
- Tratamento robusto de erros
- Logging estruturado
- Variáveis de ambiente (.env)
- Dockerização
- Publicação no Docker Hub

---

## 🚀 Tecnologias Utilizadas

- Python 3.11
- python-telegram-bot
- requests
- python-dotenv
- logging
- Docker

---

## 🏗 Arquitetura do Projeto

```
consultafiistelegram/
│
├── app/
│   ├── config.py
│   ├── consulta_fii.py
│   ├── logging_config.py
│   ├── main.py
│   └── telegram_bot.py
│
├── .env
├── .env.example
├── requirements.txt
├── fii_bot.log
└── README.md
```

---

## ⚙️ Funcionalidades

✔ Consulta de FIIs via comando `/fii TICKER`  
✔ Retorno com:

- Preço atual
- Variação percentual
- Mínima 3 meses
- Máxima 3 meses
- Média 3 meses

✔ Tratamento de:
- Ticker inválido
- Erro HTTP (401, 404 etc.)
- Falha de conexão
- Histórico indisponível
- Erros inesperados

✔ Sistema de logging com rotação de arquivos

---

## 🔐 Variáveis de Ambiente

Criar um arquivo `.env` na raiz:


TELEGRAM_TOKEN=seu_token_aqui
BRAPI_API_KEY=sua_chave_aqui


---

## ▶️ Executando Localmente

### 1️⃣ Criar ambiente virtual


python -m venv venv
source venv/bin/activate # Linux/Mac
venv\Scripts\activate # Windows


### 2️⃣ Instalar dependências


pip install -r requirements.txt


### 3️⃣ Executar


python app/main.py


---

## 🐳 Executando com Docker

### Build da imagem


docker build -t fii-bot .


### Executar container


docker run --env-file .env fii-bot


---

## 🌍 Executando via Docker Hub

Imagem pública disponível em:

wiliamamorim/fii-bot:latest

Executar diretamente:

docker run -e TELEGRAM_TOKEN=SEU_TOKEN
-e BRAPI_API_KEY=SUA_CHAVE
wiliamamorim/fii-bot:latest

[![Docker Hub](https://img.shields.io/badge/dockerhub-wiliamamorim%2Ffii--bot-blue?logo=docker)](https://hub.docker.com/r/wiliamamorim/fii-bot)
---

## 🧠 Conceitos Aplicados

- Separação de responsabilidades
- Configuração centralizada
- Tratamento estruturado de exceções
- Logging profissional com RotatingFileHandler
- Containerização
- Boas práticas de segurança (variáveis de ambiente)

---

## 📌 Melhorias Futuras

- Cache para reduzir chamadas à API
- Rate limit por usuário
- Deploy automático (CI/CD)
- Deploy em nuvem (VPS ou PaaS)
- Monitoramento

---

## 👨‍💻 Autor

Wiliam Amorim

Projeto desenvolvido para fins de estudo, portfólio e prática de backend Python.