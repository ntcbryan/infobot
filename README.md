# 🤖 WhatsApp Daily Bot

Bot de alertas diários personalizados via WhatsApp.  
Lê uma planilha Google Sheets e envia para cada usuário: horóscopo do dia + cotação da moeda favorita.

---

## 📁 Estrutura do Projeto

```
whatsapp_bot/
├── main.py                    ← Ponto de entrada
├── config.py                  ← Variáveis de ambiente
├── requirements.txt           ← Dependências Python
├── .env.example               ← Template do arquivo .env
├── .env                       ← Suas credenciais (não versionar!)
└── services/
    ├── sheets_reader.py       ← Lê a planilha Google Sheets
    ├── zodiac.py              ← Calcula o signo do usuário
    ├── horoscope.py           ← Busca horóscopo diário (API gratuita)
    ├── currency.py            ← Busca cotação de moedas (AwesomeAPI)
    ├── message_builder.py     ← Monta a mensagem personalizada
    └── sender.py              ← Envia (mock terminal ou WhatsApp API)
```

---

## 🚀 Instalação

```bash
# 1. Clone / entre na pasta
cd whatsapp_bot

# 2. Crie e ative um ambiente virtual (recomendado)
python -m venv .venv
source .venv/bin/activate      # Linux/Mac
.venv\Scripts\activate         # Windows

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Configure o .env
cp .env.example .env
# Edite o .env se necessário (a URL da planilha já vem preenchida)
```

---

## ▶️ Uso

```bash
# Rodar normalmente (modo mock — imprime no terminal)
python main.py

# Dry-run: processa tudo mas não "envia" (útil para debug)
python main.py --dry-run
```

---

## ⚙️ Variáveis de Ambiente (`.env`)

| Variável | Descrição | Padrão |
|---|---|---|
| `SHEETS_CSV_URL` | URL da planilha exportada como CSV | URL do projeto |
| `CURRENCY_API_URL` | Base URL da AwesomeAPI de cotações | `https://economia.awesomeapi.com.br/json/last` |
| `HOROSCOPE_API_URL` | Base URL da API de horóscopo | API pública gratuita |
| `SEND_MODE` | `mock` (terminal) ou `whatsapp` (API Meta) | `mock` |
| `WHATSAPP_TOKEN` | Token da WhatsApp Business API (futuro) | — |
| `WHATSAPP_PHONE_ID` | Phone ID do número Meta Business (futuro) | — |

---

## 📊 Planilha Google Sheets

A planilha deve conter as seguintes colunas:

| Coluna | Descrição |
|---|---|
| Timestamp | Data/hora do preenchimento |
| Como gostaria de ser chamado? | Nome para a saudação |
| Em que dia vc faz aniversario? | Ex: `15/03` ou `15/03/1990` |
| Qual moeda você gostaria de acompanhar? | Dólar, Euro, Bitcoin, Libra ou Iene |
| Qual tipo de noticias... | Categoria de interesse (exibida na mensagem) |
| Numero de whats app... | Ex: `5511999999999` |

---

## 💬 Exemplo de Mensagem Gerada

```
━━━━━━━━━━━━━━━━━━━━━━━
🌅 Bom dia, João!
📅 23/05/2026
━━━━━━━━━━━━━━━━━━━━━━━

✨ Horóscopo de Áries:
Novos projetos ganham força hoje. Confie na sua
intuição e não hesite em dar o primeiro passo.

💰 Cotação do dia:
  💵 Dólar (USD)
     Compra: R$ 5.2134
     Venda:  R$ 5.2190
     Variação 24h: +0.32%

📰 Interesse do dia: Tecnologia

Tenha um ótimo dia! 🚀
━━━━━━━━━━━━━━━━━━━━━━━
```

---

## 🔮 Próximos Passos (Roadmap)

- [ ] Agendamento automático com `cron` ou `APScheduler`
- [ ] Integração real com WhatsApp Business Cloud API (Meta)
- [ ] Adição de notícias via NewsAPI por categoria de interesse
- [ ] Deploy em servidor (Railway, Render, VPS)
- [ ] Painel web simples para gerenciar usuários

---

## 🛠️ APIs Utilizadas

| Serviço | URL | Custo |
|---|---|---|
| AwesomeAPI (cotações) | economia.awesomeapi.com.br | Gratuito |
| Horoscope App API | horoscope-app-api.vercel.app | Gratuito |
| Google Sheets (CSV) | docs.google.com | Gratuito |
