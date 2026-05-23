"""
services/zodiac.py
Calcula o signo do zodíaco a partir de uma data de aniversário.

Formatos aceitos para o campo 'aniversario':
  - "15/03"        → DD/MM
  - "15/03/1990"   → DD/MM/YYYY
  - "15-03"        → DD-MM
  - "março 15"     → nome do mês em PT-BR + dia (flexible)
"""
from datetime import datetime
import re

SIGNOS = [
    ("Capricórnio", (12, 22), (1, 19)),
    ("Aquário",     (1, 20),  (2, 18)),
    ("Peixes",      (2, 19),  (3, 20)),
    ("Áries",       (3, 21),  (4, 19)),
    ("Touro",       (4, 20),  (5, 20)),
    ("Gêmeos",      (5, 21),  (6, 20)),
    ("Câncer",      (6, 21),  (7, 22)),
    ("Leão",        (7, 23),  (8, 22)),
    ("Virgem",      (8, 23),  (9, 22)),
    ("Libra",       (9, 23),  (10, 22)),
    ("Escorpião",   (10, 23), (11, 21)),
    ("Sagitário",   (11, 22), (12, 21)),
]

# Mapa de nomes de meses em PT-BR → número
MESES_PT = {
    "janeiro": 1, "fevereiro": 2, "março": 3, "abril": 4,
    "maio": 5, "junho": 6, "julho": 7, "agosto": 8,
    "setembro": 9, "outubro": 10, "novembro": 11, "dezembro": 12,
}

# Nome do signo em inglês para usar nas APIs externas
SIGNO_EN = {
    "Capricórnio": "capricorn",
    "Aquário":     "aquarius",
    "Peixes":      "pisces",
    "Áries":       "aries",
    "Touro":       "taurus",
    "Gêmeos":      "gemini",
    "Câncer":      "cancer",
    "Leão":        "leo",
    "Virgem":      "virgo",
    "Libra":       "libra",
    "Escorpião":   "scorpio",
    "Sagitário":   "sagittarius",
}


def _parse_data(aniversario: str):
    """
    Extrai (dia, mes) de diversas representações textuais.
    Retorna None se não conseguir interpretar.
    """
    s = str(aniversario).strip()

    # Formatos numéricos: DD/MM, DD/MM/YYYY, DD-MM, DD-MM-YYYY
    m = re.match(r"(\d{1,2})[/\-](\d{1,2})(?:[/\-]\d{2,4})?", s)
    if m:
        return int(m.group(1)), int(m.group(2))

    # "15 de março" ou "março 15"
    s_lower = s.lower()
    for nome_mes, num_mes in MESES_PT.items():
        if nome_mes in s_lower:
            numeros = re.findall(r"\d+", s_lower)
            if numeros:
                return int(numeros[0]), num_mes

    # Tenta parsear com datetime como último recurso
    for fmt in ("%d/%m/%Y", "%d-%m-%Y", "%d/%m", "%d-%m"):
        try:
            dt = datetime.strptime(s, fmt)
            return dt.day, dt.month
        except ValueError:
            pass

    return None


def obter_signo(aniversario: str):
    """
    Recebe a string de aniversário e retorna (signo_pt, signo_en).
    Retorna ("Desconhecido", "unknown") se não conseguir calcular.
    """
    resultado = _parse_data(aniversario)
    if resultado is None:
        return "Desconhecido", "unknown"

    dia, mes = resultado

    for signo_pt, inicio, fim in SIGNOS:
        (m_ini, d_ini) = inicio
        (m_fim, d_fim) = fim

        if m_ini == m_fim:
            if mes == m_ini and d_ini <= dia <= d_fim:
                return signo_pt, SIGNO_EN[signo_pt]
        elif mes == m_ini and dia >= d_ini:
            return signo_pt, SIGNO_EN[signo_pt]
        elif mes == m_fim and dia <= d_fim:
            return signo_pt, SIGNO_EN[signo_pt]

    return "Desconhecido", "unknown"