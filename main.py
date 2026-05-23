"""
main.py — Ponto de entrada do bot de alertas diários.

Uso:
  python main.py            # roda normalmente (mock no terminal)
  python main.py --dry-run  # mostra preview sem "enviar"
"""
import sys
import time
from datetime import datetime

from services.sheets_reader import carregar_usuarios
from services.zodiac import obter_signo
from services.horoscope import obter_horoscopo
from services.currency import obter_cotacoes
from services.weather import obter_previsao
from services.news import buscar_noticias
from services.message_builder import montar_mensagem
from services.sender import enviar


def main(dry_run=False):
    inicio = datetime.now()
    print("\n" + "#" * 55)
    print("  🤖  WhatsApp Daily Bot — {}".format(inicio.strftime("%d/%m/%Y %H:%M:%S")))
    print("#" * 55)

    usuarios = carregar_usuarios()
    if not usuarios:
        print("\n[bot] Nenhum usuário encontrado. Verifique a planilha e o .env.")
        sys.exit(1)

    print("\n[bot] {} usuário(s) encontrado(s).".format(len(usuarios)))

    # Notícias são buscadas UMA única vez e compartilhadas com todos os usuários
    print("\n[bot] Buscando notícias do dia...")
    noticias = buscar_noticias(quantidade=8)

    # Clima também é fixo em SP por enquanto — busca uma vez
    print("[bot] Buscando previsão do tempo...")
    previsao_sp = obter_previsao()

    print("\n[bot] Iniciando envio...\n")

    enviados, falhas = 0, 0

    for i, usuario in enumerate(usuarios, start=1):
        print("[bot] ── Usuário {}/{} ──────────────────────".format(i, len(usuarios)))

        nome        = str(usuario.get("nome", "amigo")).strip() or "amigo"
        aniversario = str(usuario.get("aniversario", "")).strip()
        moeda       = str(usuario.get("moeda", "Dolar")).strip() or "Dolar"
        interesse   = str(usuario.get("interesse", "")).strip()
        whatsapp    = str(usuario.get("whatsapp", "")).strip()

        print("      Usuário: {} | {}".format(nome, whatsapp))

        try:
            signo_pt, signo_en = obter_signo(aniversario)
            horoscopo = obter_horoscopo(signo_en)
            cotacoes  = obter_cotacoes(moeda)

            mensagem = montar_mensagem(
                nome=nome,
                signo_pt=signo_pt,
                horoscopo=horoscopo,
                cotacoes=cotacoes,
                previsao=previsao_sp,
                noticias=noticias,
                interesse=interesse,
            )

            if dry_run:
                print(mensagem)
            else:
                sucesso = enviar(numero=whatsapp, mensagem=mensagem, nome=nome)
                print("      {}".format("✅ enviada" if sucesso else "❌ falhou"))
            enviados += 1

        except Exception as exc:
            print("      ❌ Erro: {}".format(exc))
            falhas += 1

        if i < len(usuarios):
            time.sleep(1)

    duracao = (datetime.now() - inicio).total_seconds()
    print("\n" + "#" * 55)
    print("  Concluído em {:.1f}s — Enviados: {} | Falhas: {}".format(duracao, enviados, falhas))
    print("#" * 55 + "\n")


if __name__ == "__main__":
    main(dry_run="--dry-run" in sys.argv)