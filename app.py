"""Rota do Mugiwara — guia de One Piece para quem quer começar.

Projeto final do curso Python Pro.

Como rodar:
    python app.py
e depois abrir http://127.0.0.1:5000 no navegador.
"""

import os

from dotenv import load_dotenv
from flask import Flask, abort, jsonify, render_template, request, session

import conteudo

# Lê o arquivo .env e põe o que estiver lá nas variáveis de ambiente.
load_dotenv()

CHAVE_DE_RESERVA = "chave-de-desenvolvimento-troque-no-env"
QUANTOS_DESTAQUES = 4

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", CHAVE_DE_RESERVA)


@app.route("/")
def inicio():
    """Página inicial, com alguns personagens em destaque."""
    return render_template(
        "index.html",
        destaques=conteudo.PERSONAGENS[:QUANTOS_DESTAQUES],
        total_de_personagens=len(conteudo.PERSONAGENS),
        total_de_sagas=len(conteudo.SAGAS),
    )


@app.route("/personagens")
def listar_personagens():
    """Lista os personagens, com busca por nome e filtro por grupo."""
    busca = request.args.get("busca", "")
    tripulacao = request.args.get("tripulacao", "")
    return render_template(
        "personagens.html",
        personagens=conteudo.filtrar_personagens(busca, tripulacao),
        tripulacoes=conteudo.TRIPULACOES,
        busca=busca,
        tripulacao_escolhida=tripulacao,
    )


@app.route("/personagens/<identificador>")
def ver_personagem(identificador):
    """Página de um personagem só."""
    pessoa = conteudo.buscar_por_id(identificador)
    if pessoa is None:
        abort(404)
    return render_template("personagem.html", pessoa=pessoa)


@app.route("/sagas")
def listar_sagas():
    """Linha do tempo das sagas, em ordem de episódio."""
    return render_template("sagas.html", sagas=conteudo.SAGAS)


@app.route("/quiz", methods=["GET", "POST"])
def quiz():
    """Mostra o quiz e, quando enviado, corrige e guarda o recorde."""
    if request.method == "GET":
        return render_template("quiz.html", perguntas=conteudo.PERGUNTAS)

    acertos, detalhes = conteudo.corrigir_quiz(request.form)
    recorde = session.get("recorde", 0)
    if acertos > recorde:
        recorde = acertos
        session["recorde"] = acertos
    return render_template(
        "resultado.html",
        acertos=acertos,
        total=len(conteudo.PERGUNTAS),
        detalhes=detalhes,
        recorde=recorde,
    )


@app.route("/api/personagens")
def api_personagens():
    """Devolve os personagens em JSON, para quem quiser usar os dados."""
    return jsonify(conteudo.PERSONAGENS)


@app.errorhandler(404)
def pagina_nao_encontrada(erro):
    """Página mostrada quando o endereço não existe."""
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)
