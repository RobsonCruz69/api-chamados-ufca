import os
import sqlite3
from flask import Flask, g, jsonify, request
from flasgger import Swagger

app = Flask(__name__)
app.config["DATABASE"] = os.path.join(app.instance_path, "chamados.db")

swagger_template = {
    "swagger": "2.0",
    "info": {
        "title": "API de Chamados de Suporte",
        "description": "API REST para cadastro, consulta, atualização e exclusão de chamados de suporte persistidos em SQLite.",
        "version": "1.0.0",
    },
}

swagger = Swagger(app, template=swagger_template)


def get_db():
    if "db" not in g:
        os.makedirs(app.instance_path, exist_ok=True)
        g.db = sqlite3.connect(app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(exception=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    db = get_db()
    with app.open_resource("schema.sql", mode="r", encoding="utf-8") as f:
        db.executescript(f.read())
    db.commit()


@app.cli.command("init-db")
def init_db_command():
    """Inicializa o banco de dados SQLite sem apagar registros existentes."""
    init_db()
    print("Banco de dados inicializado com sucesso.")


def row_to_dict(row):
    return {
        "id": row["id"],
        "titulo": row["titulo"],
        "descricao": row["descricao"],
        "solicitante": row["solicitante"],
        "prioridade": row["prioridade"],
        "status": row["status"],
    }


def validar_campos(dados, campos_obrigatorios):
    if not isinstance(dados, dict):
        return "Corpo da requisição deve ser um JSON válido."
    faltantes = [
        campo
        for campo in campos_obrigatorios
        if campo not in dados or not str(dados[campo]).strip()
    ]
    if faltantes:
        return f"Campos obrigatórios ausentes ou vazios: {', '.join(faltantes)}"
    return None


@app.get("/")
def inicio():
    """
    Verifica o funcionamento da API
    ---
    tags:
      - Status
    responses:
      200:
        description: API em funcionamento
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: API de chamados em funcionamento
    """
    return jsonify({"mensagem": "API de chamados em funcionamento"}), 200


@app.post("/chamados")
def criar_chamado():
    """
    Cadastra um novo chamado de suporte no SQLite
    ---
    tags:
      - Chamados
    consumes:
      - application/json
    parameters:
      - in: body
        name: body
        required: true
        description: Dados do novo chamado
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - prioridade
          properties:
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora do laboratório não aparece na rede.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
    responses:
      201:
        description: Chamado cadastrado com sucesso
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora do laboratório não aparece na rede.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
            status:
              type: string
              example: aberto
      400:
        description: Dados inválidos ou campos obrigatórios ausentes
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: "Campos obrigatórios ausentes ou vazios: titulo"
    """
    dados = request.get_json(silent=True)
    erro = validar_campos(dados, ["titulo", "descricao", "solicitante", "prioridade"])
    if erro:
        return jsonify({"mensagem": erro}), 400

    db = get_db()
    cursor = db.execute(
        """
        INSERT INTO chamados (titulo, descricao, solicitante, prioridade, status)
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            dados["titulo"].strip(),
            dados["descricao"].strip(),
            dados["solicitante"].strip(),
            dados["prioridade"].strip(),
            "aberto",
        ),
    )
    db.commit()

    chamado = db.execute(
        "SELECT id, titulo, descricao, solicitante, prioridade, status FROM chamados WHERE id = ?",
        (cursor.lastrowid,),
    ).fetchone()

    return jsonify(row_to_dict(chamado)), 201


@app.get("/chamados")
def listar_chamados():
    """
    Lista todos os chamados cadastrados no SQLite
    ---
    tags:
      - Chamados
    responses:
      200:
        description: Lista de chamados cadastrados (retorna [] quando não há registros)
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: integer
                example: 1
              titulo:
                type: string
                example: Impressora sem conexão
              descricao:
                type: string
                example: A impressora do laboratório não aparece na rede.
              solicitante:
                type: string
                example: Ana
              prioridade:
                type: string
                example: media
              status:
                type: string
                example: aberto
    """
    db = get_db()
    linhas = db.execute(
        "SELECT id, titulo, descricao, solicitante, prioridade, status FROM chamados ORDER BY id"
    ).fetchall()
    return jsonify([row_to_dict(linha) for linha in linhas]), 200


@app.get("/chamados/<int:chamado_id>")
def consultar_chamado(chamado_id):
    """
    Consulta um chamado específico pelo ID
    ---
    tags:
      - Chamados
    parameters:
      - in: path
        name: chamado_id
        type: integer
        required: true
        description: Identificador único do chamado
    responses:
      200:
        description: Chamado encontrado
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora do laboratório não aparece na rede.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
            status:
              type: string
              example: aberto
      404:
        description: Chamado não encontrado
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    db = get_db()
    chamado = db.execute(
        "SELECT id, titulo, descricao, solicitante, prioridade, status FROM chamados WHERE id = ?",
        (chamado_id,),
    ).fetchone()

    if chamado is None:
        return jsonify({"mensagem": "Chamado não encontrado"}), 404

    return jsonify(row_to_dict(chamado)), 200


@app.put("/chamados/<int:chamado_id>")
def atualizar_chamado(chamado_id):
    """
    Atualiza os dados de um chamado existente no SQLite
    ---
    tags:
      - Chamados
    consumes:
      - application/json
    parameters:
      - in: path
        name: chamado_id
        type: integer
        required: true
        description: Identificador único do chamado
      - in: body
        name: body
        required: true
        description: Novos dados do chamado
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - prioridade
            - status
          properties:
            titulo:
              type: string
              example: Impressora configurada parcialmente
            descricao:
              type: string
              example: A impressora aparece na rede, mas ainda apresenta falha ao imprimir.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: alta
            status:
              type: string
              example: em_andamento
    responses:
      200:
        description: Chamado atualizado com sucesso
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            titulo:
              type: string
              example: Impressora configurada parcialmente
            descricao:
              type: string
              example: A impressora aparece na rede, mas ainda apresenta falha ao imprimir.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: alta
            status:
              type: string
              example: em_andamento
      400:
        description: Dados inválidos ou campos obrigatórios ausentes
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: "Campos obrigatórios ausentes ou vazios: status"
      404:
        description: Chamado não encontrado
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    dados = request.get_json(silent=True)
    erro = validar_campos(
        dados, ["titulo", "descricao", "solicitante", "prioridade", "status"]
    )
    if erro:
        return jsonify({"mensagem": erro}), 400

    db = get_db()
    cursor = db.execute(
        """
        UPDATE chamados
        SET titulo = ?, descricao = ?, solicitante = ?, prioridade = ?, status = ?
        WHERE id = ?
        """,
        (
            dados["titulo"].strip(),
            dados["descricao"].strip(),
            dados["solicitante"].strip(),
            dados["prioridade"].strip(),
            dados["status"].strip(),
            chamado_id,
        ),
    )
    db.commit()

    if cursor.rowcount == 0:
        return jsonify({"mensagem": "Chamado não encontrado"}), 404

    chamado = db.execute(
        "SELECT id, titulo, descricao, solicitante, prioridade, status FROM chamados WHERE id = ?",
        (chamado_id,),
    ).fetchone()

    return jsonify(row_to_dict(chamado)), 200


@app.delete("/chamados/<int:chamado_id>")
def excluir_chamado(chamado_id):
    """
    Exclui um chamado do SQLite pelo ID
    ---
    tags:
      - Chamados
    parameters:
      - in: path
        name: chamado_id
        type: integer
        required: true
        description: Identificador único do chamado
    responses:
      204:
        description: Chamado excluído com sucesso (sem corpo na resposta)
      404:
        description: Chamado não encontrado
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    db = get_db()
    cursor = db.execute("DELETE FROM chamados WHERE id = ?", (chamado_id,))
    db.commit()

    if cursor.rowcount == 0:
        return jsonify({"mensagem": "Chamado não encontrado"}), 404

    return "", 204


if __name__ == "__main__":
    app.run(debug=True)