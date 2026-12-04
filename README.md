# Rota do Mugiwara

Site-guia de One Piece feito em Python com Flask.
Projeto final do curso Python Pro.

## O que o projeto faz

One Piece tem mais de mil episódios, e quem quer começar a assistir
trava logo de cara: não sabe por onde entrar, quem é quem, nem o que
dá para pular. Este site resolve isso em três telas:

- **Personagens** — ficha de cada um, com busca por nome e filtro por
  tripulação.
- **Sagas** — a ordem em que a história acontece, com os episódios de
  cada saga e quais são filler (inventados só para o anime).
- **Quiz** — oito perguntas para quem já assiste testar o que sabe. O
  site guarda o melhor resultado de cada visitante.

**Público-alvo:** quem nunca assistiu One Piece e se assusta com o
tamanho da série, e quem parou no meio e quer retomar.

**Problema que resolve:** transformar uma lista de mil episódios numa
rota clara, dizendo o que é essencial e o que dá para pular.

## Como rodar

Precisa do Python instalado. No terminal, dentro da pasta do projeto:

```
pip install -r requirements.txt
python app.py
```

Depois é só abrir no navegador:

```
http://127.0.0.1:5000
```

Para parar o site, aperte `Ctrl + C` no terminal.

## Antes da primeira vez

O site usa um arquivo `.env` para guardar a chave secreta das
sessões. Ele não vem junto no GitHub, de propósito. Para criar o seu:

1. Copie o arquivo `.env.example`.
2. Renomeie a cópia para `.env`.
3. Troque o texto da `SECRET_KEY` por qualquer frase.

## Os endereços do site

| Endereço | O que mostra |
|---|---|
| `/` | Página inicial |
| `/personagens` | Lista, com busca e filtro |
| `/personagens/<id>` | Ficha de um personagem |
| `/sagas` | Linha do tempo das sagas |
| `/quiz` | Quiz, e a correção ao enviar |
| `/api/personagens` | Os dados em JSON |

## Os arquivos

| Arquivo | Para que serve |
|---|---|
| `app.py` | Cria o site e define os endereços |
| `conteudo.py` | Lê os dados e faz as buscas |
| `dados/personagens.json` | Os personagens |
| `dados/sagas.json` | As sagas, em ordem |
| `dados/quiz.json` | As perguntas e o gabarito |
| `templates/` | As páginas em HTML |
| `templates/_cartao.html` | O cartão de personagem, reaproveitado |
| `static/css/estilo.css` | Todas as cores e o layout |
| `.env` | A chave secreta — fica só no seu PC |
| `.env.example` | Modelo do `.env`, esse sim vai ao GitHub |

## Como mudar o conteúdo

Não precisa mexer em Python para mudar o site. Tudo o que aparece
está nos três arquivos `.json` dentro da pasta `dados/`.

Para acrescentar um personagem, copie um bloco inteiro de
`personagens.json`, cole no fim da lista e troque os valores. O `id`
não pode repetir, porque é ele que vira o endereço da página. O campo
`cor` aceita qualquer cor em hexadecimal e pinta a borda do cartão.

> Os dados de episódios e de recompensas foram conferidos no momento
> em que o site foi montado, mas a série continua. Antes de entregar,
> vale revisar os números.

## O que ainda dá para fazer

- Pôr uma imagem de cada personagem em `static/img/`.
- Acrescentar uma página de frases.
- Deixar o visitante marcar em que episódio parou.
