"""
services/sheets_reader.py
Lê a planilha Google Sheets publicada como CSV e retorna
uma lista de dicionários com os dados de cada usuário.
"""
import pandas as pd
import requests
from io import StringIO
from config import SHEETS_CSV_URL

# Mapeamento dos cabeçalhos originais → nomes internos
COLUMN_MAP = {
    "Timestamp": "timestamp",
    "Como gostaria de ser chamado?": "nome",
    "Em que dia vc faz aniversario?": "aniversario",
    "Qual moeda você gostaria de acompanhar?": "moeda",
    "Qual tipo de noticias, você mais tem interesse em acompanhar?": "interesse",
    "Numero de whats app que gostaria de ser comunicado?": "whatsapp",
}


def _normalizar_colunas(df: pd.DataFrame) -> pd.DataFrame:
    """Tenta mapear colunas pelo nome exato ou por correspondência parcial."""
    rename = {}
    for original, interno in COLUMN_MAP.items():
        # Correspondência exata
        if original in df.columns:
            rename[original] = interno
        else:
            # Correspondência parcial (útil para variações de digitação)
            for col in df.columns:
                if interno in col.lower() or col.lower() in original.lower():
                    rename[col] = interno
                    break
    return df.rename(columns=rename)


def carregar_usuarios() -> list[dict]:
    """
    Faz o download do CSV público do Google Sheets e retorna
    uma lista de dicts com os dados normalizados de cada usuário.

    Returns:
        Lista de dicionários com chaves: timestamp, nome, aniversario,
        moeda, interesse, whatsapp.
    """
    try:
        response = requests.get(SHEETS_CSV_URL, timeout=15)
        response.raise_for_status()
    except requests.RequestException as exc:
        print(f"[sheets_reader] Erro ao baixar planilha: {exc}")
        return []

    df = pd.read_csv(StringIO(response.text))
    df = _normalizar_colunas(df)

    # Garante que colunas essenciais existam (preenche com vazio se faltar)
    for col in COLUMN_MAP.values():
        if col not in df.columns:
            df[col] = ""

    # Remove linhas sem número de WhatsApp
    df = df[df["whatsapp"].notna() & (df["whatsapp"].astype(str).str.strip() != "")]

    usuarios = df.to_dict(orient="records")
    print(f"[sheets_reader] {len(usuarios)} usuário(s) carregado(s) da planilha.")
    return usuarios
