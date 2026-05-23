"""
services/horoscope.py
Busca o horóscopo diário via API pública gratuita.

Endpoint: https://horoscope-app-api.vercel.app/api/v1/get-horoscope/daily
Parâmetros: sign=<signo_en>&day=today
"""
import requests
from config import HOROSCOPE_API_URL

# Traduções de termos comuns que a API retorna em inglês
_TRADUCOES = {
    "love": "Amor",
    "career": "Carreira",
    "health": "Saúde",
    "today": "hoje",
    "yesterday": "ontem",
    "tomorrow": "amanhã",
}

# Horóscopo fictício quando a API falhar (para mock funcionar offline)
_MOCK_HOROSCOPO = {
    "aries":       "Novos projetos ganham força hoje. Confie na sua intuição e não hesite em dar o primeiro passo.",
    "taurus":      "A estabilidade financeira está em alta. Bom dia para revisar investimentos e planejar o futuro.",
    "gemini":      "Sua comunicação estará afiada. Aproveite para resolver pendências e reconectar com pessoas queridas.",
    "cancer":      "Emoções à flor da pele pedem atenção. Reserve um tempo para si mesmo e recarregue as energias.",
    "leo":         "O protagonismo é seu hoje! Apresentações e reuniões tendem a correr muito bem.",
    "virgo":       "Detalhes fazem a diferença. Um olhar minucioso sobre seus projetos trará resultados surpreendentes.",
    "libra":       "O equilíbrio nas relações é o tema do dia. Conversas honestas fortalecem vínculos.",
    "scorpio":     "Sua perspicácia está no pico. Confie nos seus instintos para tomar decisões importantes.",
    "sagittarius": "Expansão e aprendizado estão em foco. Um novo conhecimento pode abrir portas inesperadas.",
    "capricorn":   "Disciplina e foco trazem recompensas. Metas de longo prazo avançam significativamente hoje.",
    "aquarius":    "Inovação e criatividade estão fluindo. Compartilhe suas ideias — elas têm mais valor do que imagina.",
    "pisces":      "Intuição e sensibilidade estão elevadas. Arte, música ou meditação renovam sua energia interior.",
    "unknown":     "O universo guarda surpresas para você hoje. Mantenha a mente aberta para novas possibilidades.",
}


def obter_horoscopo(signo_en: str) -> str:
    """
    Retorna o texto do horóscopo diário para o signo informado (em inglês).

    Args:
        signo_en: nome do signo em inglês minúsculo, ex: "aries"

    Returns:
        Texto do horóscopo em português.
    """
    if signo_en == "unknown":
        return _MOCK_HOROSCOPO["unknown"]

    url = f"{HOROSCOPE_API_URL}?sign={signo_en}&day=today"

    try:
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        dados = resp.json()

        # Estrutura esperada: {"data": {"horoscope_data": "..."}, "status": 200}
        texto = (
            dados.get("data", {}).get("horoscope_data")
            or dados.get("horoscope")
            or dados.get("description")
            or ""
        )

        if texto:
            return _traduzir_basico(texto)

    except requests.RequestException:
        pass  # Cai no fallback abaixo

    # Fallback: texto local em PT-BR
    return _MOCK_HOROSCOPO.get(signo_en.lower(), _MOCK_HOROSCOPO["unknown"])


def _traduzir_basico(texto: str) -> str:
    """Substitui termos comuns em inglês por português (tradução simples)."""
    for en, pt in _TRADUCOES.items():
        texto = texto.replace(en, pt)
    return texto
