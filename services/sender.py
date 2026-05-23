"""
services/sender.py
Mock (terminal) ou WhatsApp Business API (futuro).
"""
import requests
from config import SEND_MODE, WHATSAPP_TOKEN, WHATSAPP_PHONE_ID


def enviar(numero, mensagem, nome=""):
    if SEND_MODE == "mock":
        return _enviar_mock(numero, mensagem, nome)
    elif SEND_MODE == "whatsapp":
        return _enviar_whatsapp(numero, mensagem)
    else:
        print("[sender] SEND_MODE inválido: '{}'. Use 'mock' ou 'whatsapp'.".format(SEND_MODE))
        return False


def _enviar_mock(numero, mensagem, nome=""):
    destino = "{} ({})".format(nome, numero) if nome else numero
    print("\n" + "=" * 55)
    print("  📲  MOCK — Mensagem para: {}".format(destino))
    print("=" * 55)
    print(mensagem)
    print("=" * 55 + "\n")
    return True


def _sanitizar_numero(numero):
    """Remove não-dígitos e adiciona DDI 55 (Brasil) se necessário."""
    digits = "".join(c for c in str(numero) if c.isdigit())
    # Número brasileiro sem DDI: até 11 dígitos (DDD + número)
    if len(digits) <= 11:
        digits = "55" + digits
    return digits


def _enviar_whatsapp(numero, mensagem):
    if not WHATSAPP_TOKEN or not WHATSAPP_PHONE_ID:
        print("[sender] Configure WHATSAPP_TOKEN e WHATSAPP_PHONE_ID no .env")
        return False

    url = "https://graph.facebook.com/v19.0/{}/messages".format(WHATSAPP_PHONE_ID)
    headers = {
        "Authorization": "Bearer {}".format(WHATSAPP_TOKEN),
        "Content-Type": "application/json",
    }
    payload = {
        "messaging_product": "whatsapp",
        "to": _sanitizar_numero(numero),
        "type": "text",
        "text": {"body": mensagem},
    }
    try:
        resp = requests.post(url, json=payload, headers=headers, timeout=15)
        resp.raise_for_status()
        print("[sender] ✅  Enviado para {}".format(numero))
        return True
    except requests.RequestException as exc:
        print("[sender] ❌  Falha para {}: {}".format(numero, exc))
        return False