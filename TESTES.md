# Registro de Testes Manuais — Persistência em SQLite (Swagger UI)

Testes executados em `http://127.0.0.1:5000/apidocs/` após inicializar o banco com `uv run flask --app app init-db`.

## 1. Cadastro e persistência após reiniciar a API
- **Operação:** `POST /chamados` (1º chamado)
- **JSON enviado:**
```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```
- **Resposta:** HTTP `201`, retornado chamado com ID gerado (`1`) e `"status": "aberto"`.
- **Operação:** `POST /chamados` (2º chamado, para validar isolamento entre registros)
- **JSON enviado:**
```json
{
  "titulo": "Erro no acesso ao sistema",
  "descricao": "Usuário não consegue autenticar no portal acadêmico.",
  "solicitante": "Carlos",
  "prioridade": "alta"
}
```
- **Resposta:** HTTP `201`, retornado chamado com ID gerado (`2`) e `"status": "aberto"`.
- **Reinicio da API:** Servidor encerrado (`Ctrl + C`) e iniciado novamente (`uv run flask --app app run`).
- **Verificação:** `GET /chamados/1` retornou HTTP `200` com os dados do chamado `1`, e `GET /chamados` retornou HTTP `200` com ambos os registros persistidos.

## 2. Atualização e persistência após reiniciar a API
- **Operação:** `PUT /chamados/1`
- **JSON enviado:**
```json
{
  "titulo": "Impressora em manutenção",
  "descricao": "Cabo de rede substituído, aguardando teste de impressão.",
  "solicitante": "Ana",
  "prioridade": "alta",
  "status": "em_andamento"
}
```
- **Resposta:** HTTP `200`, ID `1` preservado e campos atualizados.
- **Reinicio da API:** Servidor encerrado e iniciado novamente.
- **Verificação:** `GET /chamados/1` retornou HTTP `200` com os novos dados; `GET /chamados/2` retornou HTTP `200` confirmando que o segundo chamado não foi modificado.

## 3. Exclusão e persistência após reiniciar a API
- **Operação:** `DELETE /chamados/1`
- **Resposta:** HTTP `204`, sem corpo na resposta.
- **Reinicio da API:** Servidor encerrado e iniciado novamente.
- **Verificação:** `GET /chamados/1` retornou HTTP `404` com `{"mensagem": "Chamado não encontrado"}`; `GET /chamados` retornou HTTP `200` contendo apenas o chamado de ID `2`.

## 4. Testes com ID inexistente
- **Consulta (`GET /chamados/99`):** HTTP `404` com `{"mensagem": "Chamado não encontrado"}`.
- **Atualização (`PUT /chamados/99`):** HTTP `404` com `{"mensagem": "Chamado não encontrado"}`, sem alterar os registros existentes.
- **Exclusão (`DELETE /chamados/99`):** HTTP `404` com `{"mensagem": "Chamado não encontrado"}`, sem alterar os registros existentes.