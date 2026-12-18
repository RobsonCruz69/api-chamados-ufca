# API de Chamados de Suporte — Atividade #4 (ADS0021)

## Identificação do Estudante
- **Nome completo:** Francisco Robson Paulino Cruz
- **Matrícula:** 2025014458
- **Curso:** Análise e Desenvolvimento de Sistemas / CEAD - Icó - Tecnológico - EAD - MTN

## Objetivo do Projeto
Evoluir a API REST de chamados de suporte em Flask para persistir todas as operações do CRUD (`POST`, `GET`, `PUT` e `DELETE`) em um banco de dados SQLite, mantendo a documentação com Flasgger (Swagger 2.0).

## Requisitos e Instalação das Dependências
- Python 3.12+
- [`uv`](https://docs.astral.sh/uv/) instalado

Na raiz do projeto, execute:

```bash
uv sync --locked
```

## Inicialização do Banco de Dados
Para criar o arquivo SQLite em `instance/chamados.db` a partir do `schema.sql` (sem apagar registros caso o banco já exista):

```bash
uv run flask --app app init-db
```

## Execução da Aplicação
Para executar localmente:

```bash
uv run flask --app app run
```

Para executar no GitHub Codespaces (ou expondo na rede):

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

## Documentação da API (Swagger / Flasgger)
Com o servidor em execução, acesse:
- **Swagger UI:** `http://127.0.0.1:5000/apidocs/`
- **Especificação OpenAPI (JSON):** `http://127.0.0.1:5000/apispec_1.json`

## Endpoints Disponíveis
- `GET /` — Verifica se a API está em funcionamento (`200 OK`).
- `POST /chamados` — Cadastra um novo chamado no SQLite (`201 Created`).
- `GET /chamados` — Lista todos os chamados persistidos (`200 OK`).
- `GET /chamados/{chamado_id}` — Consulta um chamado específico pelo ID (`200 OK` ou `404 Not Found`).
- `PUT /chamados/{chamado_id}` — Atualiza um chamado existente preservando o ID (`200 OK` ou `404 Not Found`).
- `DELETE /chamados/{chamado_id}` — Remove um chamado do banco (`204 No Content`, sem corpo, ou `404 Not Found`).

## Exemplos de JSON

### Cadastro (`POST /chamados`)
```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

### Atualização (`PUT /chamados/{chamado_id}`)
```json
{
  "titulo": "Impressora em manutenção",
  "descricao": "Cabo de rede substituído, aguardando teste de impressão.",
  "solicitante": "Ana",
  "prioridade": "alta",
  "status": "em_andamento"
}
```

## Registro de Testes
Os testes manuais de persistência realizados na Swagger UI estão documentados em [`TESTES.md`](TESTES.md).