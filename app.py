from flask import Flask, jsonify, request
from flasgger import Swagger

app = Flask(__name__)

swagger_template = {
    "swagger": "2.0",
    "info": {
        "title": "API de Chamados de Suporte",
        "description": "API REST para cadastro, consulta, atualização e exclusão de chamados de suporte em memória.",
        "version": "1.0.0",
    },
}

swagger = Swagger(app, template=swagger_template)

# Armazenamento em memória
chamados = []
proximo_id = 1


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
    Cadastra um novo chamado de suporte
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
    """
    global proximo_id
    dados = request.get_json()

    novo_chamado = {
        "id": proximo_id,
        "titulo": dados["titulo"],
        "descricao": dados["descricao"],
        "solicitante": dados["solicitante"],
        "prioridade": dados["prioridade"],
        "status": "aberto",
    }

    chamados.append(novo_chamado)
    proximo_id += 1

    return jsonify(novo_chamado), 201


@app.get("/chamados")
def listar_chamados():
    """
    Lista todos os chamados cadastrados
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
    return jsonify(chamados), 200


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
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return jsonify(chamado), 200

    return jsonify({"mensagem": "Chamado não encontrado"}), 404


@app.put("/chamados/<int:chamado_id>")
def atualizar_chamado(chamado_id):
    """
    Atualiza os dados de um chamado existente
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
            - status
            - prioridade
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
            status:
              type: string
              example: em_andamento
            prioridade:
              type: string
              example: alta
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
            status:
              type: string
              example: em_andamento
            prioridade:
              type: string
              example: alta
      404:
        description: Chamado não encontrado
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    dados = request.get_json()

    for chamado in chamados:
        if chamado["id"] == chamado_id:
            chamado["titulo"] = dados["titulo"]
            chamado["descricao"] = dados["descricao"]
            chamado["solicitante"] = dados["solicitante"]
            chamado["status"] = dados["status"]
            chamado["prioridade"] = dados["prioridade"]
            return jsonify(chamado), 200

    return jsonify({"mensagem": "Chamado não encontrado"}), 404


@app.delete("/chamados/<int:chamado_id>")
def excluir_chamado(chamado_id):
    """
    Exclui um chamado pelo ID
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
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            chamados.pop(indice)
            return "", 204

    return jsonify({"mensagem": "Chamado não encontrado"}), 404


if __name__ == "__main__":
    app.run(debug=True)