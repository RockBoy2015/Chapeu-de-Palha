"""Carrega e filtra os dados do site.

Os dados ficam em arquivos JSON dentro da pasta dados/. Este módulo
só lê esses arquivos e oferece funções de busca, para que o app.py
cuide apenas das páginas.
"""

import json
from pathlib import Path

PASTA_DE_DADOS = Path(__file__).parent / "dados"


def ler_json(nome_do_arquivo):
    """Lê um arquivo JSON da pasta de dados e devolve o conteúdo."""
    caminho = PASTA_DE_DADOS / nome_do_arquivo
    with open(caminho, encoding="utf-8") as arquivo:
        return json.load(arquivo)


def formatar_recompensa(valor):
    """Formata a recompensa para exibição limpa nos cartões e fichas."""
    if not valor:
        return "Recompensa desconhecida"
    texto = str(valor).strip()
    baixo = texto.lower()
    if baixo in {"não possui", "nao possui", "sem recompensa"}:
        return "Sem recompensa"
    if "desconhecid" in baixo:
        return "Recompensa desconhecida"
    if "berries" in baixo:
        return texto
    return f"{texto} berries"


PERSONAGENS = ler_json("personagens.json")
for pessoa in PERSONAGENS:
    pessoa["recompensa_formatada"] = formatar_recompensa(pessoa.get("recompensa"))

SAGAS = ler_json("sagas.json")
PERGUNTAS = ler_json("quiz.json")

# Lista de tripulações sem repetição, para montar o filtro da página.
TRIPULACOES = sorted({pessoa["tripulacao"] for pessoa in PERSONAGENS})


def buscar_por_id(identificador):
    """Devolve o personagem com esse id, ou None se não existir."""
    for pessoa in PERSONAGENS:
        if pessoa["id"] == identificador:
            return pessoa
    return None


def filtrar_personagens(busca="", tripulacao=""):
    """Filtra os personagens pelo nome digitado e pela tripulação."""
    busca = busca.strip().lower()
    encontrados = []
    for pessoa in PERSONAGENS:
        texto = pessoa["nome"] + " " + pessoa["epiteto"]
        combina_nome = busca in texto.lower()
        combina_grupo = not tripulacao or pessoa["tripulacao"] == tripulacao
        if combina_nome and combina_grupo:
            encontrados.append(pessoa)
    return encontrados


def corrigir_quiz(respostas_enviadas):
    """Compara as respostas com o gabarito e devolve o resultado.

    Recebe um dicionário no formato {número da pergunta: resposta} e
    devolve quantos acertos houve e a lista detalhada de cada questão.
    """
    acertos = 0
    detalhes = []
    for numero, questao in enumerate(PERGUNTAS):
        marcada = respostas_enviadas.get(str(numero), "")
        certa = marcada == questao["resposta"]
        if certa:
            acertos += 1
        detalhes.append({
            "pergunta": questao["pergunta"],
            "marcada": marcada or "(em branco)",
            "correta": questao["resposta"],
            "acertou": certa,
        })
    return acertos, detalhes