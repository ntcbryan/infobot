"""
config.py — Carrega e valida todas as variáveis de ambiente do projeto.
"""
import os
from dotenv import load_dotenv

load_dotenv()

SHEETS_CSV_URL: str = os.getenv(
    "SHEETS_CSV_URL",
    "https://docs.google.com/spreadsheets/d/e/2PACX-1vSsMlqt6v0AFgK7NNAY5xnD_PsXXzfd5pOiiLVF8zT6vg3r-vRROCM-a8v2lUatB2S4_Q8LXc85cVsm/pub?output=csv",
)

CURRENCY_API_URL: str = os.getenv(
    "CURRENCY_API_URL",
    "https://economia.awesomeapi.com.br/json/last",
)

HOROSCOPE_API_URL: str = os.getenv(
    "HOROSCOPE_API_URL",
    "https://horoscope-app-api.vercel.app/api/v1/get-horoscope/daily",
)

SEND_MODE: str = os.getenv("SEND_MODE", "mock")  # "mock" | "whatsapp"

# (Futuro) WhatsApp Business API
WHATSAPP_TOKEN: str = os.getenv("WHATSAPP_TOKEN", "")
WHATSAPP_PHONE_ID: str = os.getenv("WHATSAPP_PHONE_ID", "")
