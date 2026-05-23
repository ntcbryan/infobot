"""
services/message_builder.py
Monta a mensagem personalizada para cada usuário.
"""
from datetime import datetime

SIGNO_EMOJI = {
    "Áries":       "♈",
    "Touro":       "♉",
    "Gêmeos":      "♊",
    "Câncer":      "♋",
    "Leão":        "♌",
    "Virgem":      "♍",
    "Libra":       "♎",
    "Escorpião":   "♏",
    "Sagitário":   "♐",
    "Capricórnio": "♑",
    "Aquário":     "♒",
    "Peixes":      "♓",
    "Desconhecido":"✨",
}


def _saudacao():
    hora = datetime.now().hour
    if hora < 12:
        return "Bom dia"
    elif hora < 18:
        return "Boa tarde"
    return "Boa noite"


def _bloco_cotacoes(cotacoes):
    if isinstance(cotacoes, dict):
        cotacoes = [cotacoes]
    linhas = []
    for c in cotacoes:
        if c.get("erro"):
            linhas.append("  💵 {}\n     Indisponível no momento".format(c["nome"]))
        else:
            linhas.append(
                "  💵 {nome}\n"
                "     Compra: R$ {compra:.4f}  |  Venda: R$ {venda:.4f}\n"
                "     Variação 24h: {variacao}".format(
                    nome=c["nome"],
                    compra=c["compra"],
                    venda=c["venda"],
                    variacao=c["variacao"],
                )
            )
    return "\n\n".join(linhas)


def _bloco_clima(previsao):
    if not previsao or previsao.get("erro"):
        return "🌡️ Previsão do tempo indisponível no momento"
    return (
        "{emoji} {descricao} — {cidade}\n"
        "Máx: {max:.0f}°C\n"
        "Mín: {min:.0f}°C\n"
        "Chance de chuva: {chuva}%"
    ).format(
        emoji=previsao["emoji"],
        descricao=previsao["descricao"],
        cidade=previsao["cidade"],
        max=previsao["max_temp"],
        min=previsao["min_temp"],
        chuva=previsao["chuva_pct"],
    )


def _bloco_noticias(noticias):
    if not noticias:
        return "📰 Notícias indisponíveis no momento."
    fonte = noticias[0].get("fonte", "")
    cabecalho = "📰 Principais notícias{}:".format(
        " — {}".format(fonte) if fonte else ""
    )
    manchetes = "\n".join(
        "{} {}".format(n["emoji"], n["titulo"]) for n in noticias
    )
    return "{}\n{}".format(cabecalho, manchetes)


def montar_mensagem(nome, signo_pt, horoscopo, cotacoes,
                    previsao=None, noticias=None, interesse=""):
    saudacao    = _saudacao()
    data_hoje   = datetime.now().strftime("%d/%m/%Y")
    emoji_signo = SIGNO_EMOJI.get(signo_pt, "✨")

    mensagem = (
        "{saudacao}, {nome}\n"
        "{data}\n"
        "\n"
        "Horóscopo de hoje\n"
        "{emoji_signo} {horoscopo}\n"
        "\n"
        "{cotacoes}\n"
        "\n"
        "{clima}\n"
        "\n"
        "{noticias}\n"
    ).format(
        saudacao=saudacao,
        nome=nome,
        data=data_hoje,
        emoji_signo=emoji_signo,
        horoscopo=horoscopo,
        cotacoes=_bloco_cotacoes(cotacoes),
        clima=_bloco_clima(previsao),
        noticias=_bloco_noticias(noticias),
    )

    return mensagem