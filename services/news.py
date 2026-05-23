"""
services/news.py
Busca as principais notícias do dia via RSS feeds brasileiros.

Fontes (tentadas em ordem até ter resultado):
  1. CNN Brasil
  2. G1 (Globo)
  3. UOL Notícias
  4. Folha de S.Paulo

Atribui automaticamente um emoji temático a cada manchete
com base em palavras-chave do título.
"""
import feedparser
from datetime import datetime

# ── Fontes RSS ────────────────────────────────────────────────────────────
FONTES = [
    {
        "nome": "CNN Brasil",
        "url":  "https://www.cnnbrasil.com.br/feed/",
    },
    {
        "nome": "G1",
        "url":  "https://g1.globo.com/rss/g1/",
    },
    {
        "nome": "UOL",
        "url":  "https://rss.uol.com.br/feed/noticias.xml",
    },
    {
        "nome": "Folha",
        "url":  "https://feeds.folha.uol.com.br/emcimadahora/rss091.xml",
    },
]

# ── Mapa de palavras-chave → emoji ────────────────────────────────────────
# As chaves são verificadas no título em lowercase.
# A primeira que bater ganha; coloque as mais específicas primeiro.
KEYWORD_EMOJI = [
    # Esportes
    (["futebol", "gol", "copa", "campeonato", "flamengo", "corinthians",
      "palmeiras", "são paulo fc", "vasco", "santos fc", "grêmio",
      "cruzeiro", "atletico", "botafogo", "brasileirao", "libertadores",
      "nba", "nfl", "f1", "formula 1", "olimp"], "⚽"),
    # Política
    (["lula", "bolsonaro", "congresso", "senado", "câmara", "eleição",
      "governo federal", "ministério", "stf", "supremo", "presidente",
      "governador", "prefeito", "partido", "voto", "impeachment"], "🏛️"),
    # Economia / finanças
    (["economia", "inflação", "pib", "juros", "selic", "dólar", "bolsa",
      "mercado", "imposto", "taxa", "banco", "real", "crédito",
      "desemprego", "emprego"], "💰"),
    # Combustível / energia
    (["gasolina", "diesel", "combustível", "petrobras", "petróleo",
      "gás", "energia elétrica", "luz", "apagão"], "⛽"),
    # Saúde
    (["saúde", "hospital", "médico", "vacina", "doença", "câncer",
      "vírus", "dengue", "covid", "sus", "remédio", "órgão",
      "doador", "transplante"], "🏥"),
    # Tecnologia
    (["tecnologia", "ia", "inteligência artificial", "celular", "iphone",
      "android", "google", "meta", "microsoft", "startup", "app",
      "hacker", "cibersegurança", "bitcoin", "cripto"], "💻"),
    # Internacional / mundo
    (["guerra", "ucrânia", "rússia", "israel", "gaza", "china", "eua",
      "trump", "onu", "otan", "europa", "oriente médio", "cuba",
      "venezuela", "argentina", "conflito", "bomba"], "🌍"),
    # Segurança pública / crime
    (["polícia", "crime", "preso", "operação", "tráfico", "milícia",
      "assalto", "morte", "homicídio", "solto", "justiça", "stj",
      "condenado", "investigação"], "⚖️"),
    # Educação
    (["escola", "professor", "educação", "enem", "universidade",
      "greve", "mec", "faculdade", "aluno"], "📚"),
    # Entretenimento / cultura
    (["filme", "série", "netflix", "música", "show", "prêmio",
      "oscar", "grammy", "novela", "celebridade", "cantor",
      "ator", "atriz", "instagram", "tiktok", "mc ", "funk"], "🎬"),
    # Meio ambiente / clima
    (["clima", "chuva", "enchente", "seca", "desastre", "terremoto",
      "furacão", "amazônia", "desmatamento", "queimada"], "🌱"),
    # Infraestrutura / transporte
    (["rodovia", "estrada", "acidente", "trânsito", "metrô", "ônibus",
      "trem", "avião", "aeroporto", "porto", "navio"], "🚗"),
    # Subsídio / benefício social
    (["subsídio", "benefício", "bolsa família", "bpc", "auxílio",
      "previdência", "aposentadoria", "salário mínimo"], "🤝"),
    # Comércio / consumo
    (["amazon", "shein", "shopee", "magazine", "mercado livre",
      "importação", "taxa", "compra online", "e-commerce",
      "procon", "consumidor"], "🛍️"),
]

EMOJI_PADRAO = "📢"


def _emoji_para_titulo(titulo: str) -> str:
    """Retorna o emoji mais adequado para a manchete."""
    titulo_lower = titulo.lower()
    for keywords, emoji in KEYWORD_EMOJI:
        for kw in keywords:
            if kw in titulo_lower:
                return emoji
    return EMOJI_PADRAO


def _limpar_titulo(titulo: str) -> str:
    """Remove espaços extras e tags HTML residuais."""
    import re
    titulo = re.sub(r"<[^>]+>", "", titulo)  # remove HTML tags
    return " ".join(titulo.split()).strip()


def buscar_noticias(quantidade: int = 8) -> list:
    """
    Tenta cada fonte RSS em ordem até obter manchetes.

    Args:
        quantidade: número máximo de manchetes a retornar.

    Returns:
        Lista de dicts: [{"emoji": str, "titulo": str, "fonte": str}]
        Lista vazia se todas as fontes falharem.
    """
    for fonte in FONTES:
        try:
            feed = feedparser.parse(fonte["url"])

            # feedparser não lança exceção em falha de rede — verifica status
            status = getattr(feed, "status", 200)
            if status not in (200, 301, 302) or not feed.entries:
                print("[news] {} retornou status {} ou sem entradas.".format(
                    fonte["nome"], status))
                continue

            noticias = []
            for entry in feed.entries[:quantidade]:
                titulo = _limpar_titulo(entry.get("title", ""))
                if not titulo:
                    continue
                noticias.append({
                    "emoji":  _emoji_para_titulo(titulo),
                    "titulo": titulo,
                    "fonte":  fonte["nome"],
                })

            if noticias:
                print("[news] {} manchetes obtidas de {}.".format(
                    len(noticias), fonte["nome"]))
                return noticias

        except Exception as exc:
            print("[news] Erro em {}: {}".format(fonte["nome"], exc))
            continue

    print("[news] ⚠️  Nenhuma fonte de notícias disponível.")
    return []