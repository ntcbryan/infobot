"""
services/currency.py
Busca a cotação de moedas via AwesomeAPI (gratuita, sem chave).

Suporta múltiplas moedas separadas por vírgula, ex: "Dolar, Euro"
"""
import requests
from config import CURRENCY_API_URL

MOEDA_MAP = {
    "dólar": "USD-BRL",
    "dolar": "USD-BRL",
    "usd":   "USD-BRL",
    "dollar":"USD-BRL",
    "euro":  "EUR-BRL",
    "eur":   "EUR-BRL",
    "bitcoin":"BTC-BRL",
    "btc":   "BTC-BRL",
    "libra": "GBP-BRL",
    "gbp":   "GBP-BRL",
    "iene":  "JPY-BRL",
    "jpy":   "JPY-BRL",
}

NOMES_AMIGAVEIS = {
    "USD-BRL": "Dólar (USD)",
    "EUR-BRL": "Euro (EUR)",
    "BTC-BRL": "Bitcoin (BTC)",
    "GBP-BRL": "Libra (GBP)",
    "JPY-BRL": "Iene (JPY)",
}


def _resolver_par(moeda_texto):
    chave = moeda_texto.lower().strip()
    for palavra, par in MOEDA_MAP.items():
        if palavra in chave:
            return par
    return "USD-BRL"


def _buscar_par(par):
    """Busca um único par na API e retorna dict com resultado."""
    url = "{}/{}".format(CURRENCY_API_URL, par)
    try:
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        dados = resp.json()
        chave_json = par.replace("-", "")
        info = dados.get(chave_json, {})
        bid = float(info.get("bid", 0))
        ask = float(info.get("ask", 0))
        variacao = float(info.get("pctChange", 0))
        sinal = "+" if variacao >= 0 else ""
        return {
            "par": par,
            "nome": NOMES_AMIGAVEIS.get(par, par),
            "compra": bid,
            "venda": ask,
            "variacao": "{}{:.2f}%".format(sinal, variacao),
            "erro": None,
        }
    except requests.RequestException as exc:
        return {
            "par": par,
            "nome": NOMES_AMIGAVEIS.get(par, par),
            "compra": 0.0,
            "venda": 0.0,
            "variacao": "N/A",
            "erro": str(exc),
        }


def obter_cotacoes(moeda_texto):
    """
    Aceita texto com uma ou mais moedas separadas por vírgula.
    Ex: "Dolar, Euro"  →  retorna lista de dicts de cotação.
    """
    # Separa múltiplas moedas
    itens = [m.strip() for m in str(moeda_texto).split(",") if m.strip()]
    if not itens:
        itens = ["Dolar"]

    # Remove duplicatas mantendo a ordem
    pares_vistos = []
    pares_unicos = []
    for item in itens:
        par = _resolver_par(item)
        if par not in pares_vistos:
            pares_vistos.append(par)
            pares_unicos.append(par)

    return [_buscar_par(par) for par in pares_unicos]


# Compat: mantém função singular para não quebrar outros módulos
def obter_cotacao(moeda_texto):
    return obter_cotacoes(moeda_texto)[0]