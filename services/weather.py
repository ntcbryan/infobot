"""
services/weather.py
Busca previsão do tempo via Open-Meteo (gratuita, sem chave de API).

Atualmente fixo para São Paulo — preparado para receber cidade/coordenadas
dinâmicas vindas do formulário em versões futuras.
"""
import requests

# ── Cidades pré-configuradas (futuro: virá do Google Sheets) ──────────────
CIDADES = {
    "sao paulo": {"nome": "São Paulo", "lat": -23.5505, "lon": -46.6333},
    "são paulo": {"nome": "São Paulo", "lat": -23.5505, "lon": -46.6333},
    "sp":        {"nome": "São Paulo", "lat": -23.5505, "lon": -46.6333},
    "rio de janeiro": {"nome": "Rio de Janeiro", "lat": -22.9068, "lon": -43.1729},
    "rj":        {"nome": "Rio de Janeiro", "lat": -22.9068, "lon": -43.1729},
    "belo horizonte": {"nome": "Belo Horizonte", "lat": -19.9191, "lon": -43.9386},
    "bh":        {"nome": "Belo Horizonte",  "lat": -19.9191, "lon": -43.9386},
}

# Padrão enquanto a cidade não vem do formulário
CIDADE_PADRAO = "sao paulo"

# ── WMO Weather Codes → (emoji, descrição PT-BR) ─────────────────────────
# https://open-meteo.com/en/docs#weathervariables
WMO_MAP = {
    0:  ("☀️",  "Céu limpo"),
    1:  ("🌤️",  "Predominantemente limpo"),
    2:  ("⛅",  "Parcialmente nublado"),
    3:  ("☁️",  "Nublado"),
    45: ("🌫️",  "Neblina"),
    48: ("🌫️",  "Geada com neblina"),
    51: ("🌦️",  "Garoa leve"),
    53: ("🌦️",  "Garoa moderada"),
    55: ("🌧️",  "Garoa intensa"),
    61: ("🌧️",  "Chuva leve"),
    63: ("🌧️",  "Chuva moderada"),
    65: ("🌧️",  "Chuva forte"),
    71: ("🌨️",  "Neve leve"),
    73: ("🌨️",  "Neve moderada"),
    75: ("❄️",  "Neve forte"),
    80: ("🌦️",  "Pancadas de chuva leves"),
    81: ("🌧️",  "Pancadas de chuva moderadas"),
    82: ("⛈️",  "Pancadas de chuva fortes"),
    95: ("⛈️",  "Trovoada"),
    96: ("⛈️",  "Trovoada com granizo leve"),
    99: ("⛈️",  "Trovoada com granizo intenso"),
}


def _resolver_cidade(cidade_texto=None):
    """Retorna o dict da cidade. Usa padrão SP se não informada."""
    if not cidade_texto:
        return CIDADES[CIDADE_PADRAO]
    chave = str(cidade_texto).lower().strip()
    return CIDADES.get(chave, CIDADES[CIDADE_PADRAO])


def obter_previsao(cidade_texto=None):
    """
    Busca a previsão do dia para a cidade informada.

    Args:
        cidade_texto: nome da cidade (futuro: virá do formulário).
                      None ou vazio → usa São Paulo.

    Returns:
        dict com:
          cidade     : str  — nome amigável da cidade
          emoji      : str  — emoji representando o clima
          descricao  : str  — descrição do tempo
          max_temp   : float
          min_temp   : float
          chuva_pct  : int  — probabilidade de chuva em %
          erro       : str | None
    """
    cidade = _resolver_cidade(cidade_texto)

    url = (
        "https://api.open-meteo.com/v1/forecast"
        "?latitude={lat}&longitude={lon}"
        "&daily=temperature_2m_max,temperature_2m_min,"
        "precipitation_probability_max,weathercode"
        "&timezone=America%2FSao_Paulo"
        "&forecast_days=1"
    ).format(lat=cidade["lat"], lon=cidade["lon"])

    try:
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        dados = resp.json()
        daily = dados.get("daily", {})

        weathercode = int(daily.get("weathercode", [0])[0])
        max_temp    = float(daily.get("temperature_2m_max", [0])[0])
        min_temp    = float(daily.get("temperature_2m_min", [0])[0])
        chuva_pct   = int(daily.get("precipitation_probability_max", [0])[0])

        emoji, descricao = WMO_MAP.get(weathercode, ("🌡️", "Tempo variável"))

        return {
            "cidade":    cidade["nome"],
            "emoji":     emoji,
            "descricao": descricao,
            "max_temp":  max_temp,
            "min_temp":  min_temp,
            "chuva_pct": chuva_pct,
            "erro":      None,
        }

    except requests.RequestException as exc:
        return {
            "cidade":    cidade["nome"],
            "emoji":     "🌡️",
            "descricao": "Indisponível",
            "max_temp":  0.0,
            "min_temp":  0.0,
            "chuva_pct": 0,
            "erro":      str(exc),
        }