# Registro de Testes Manuais — Swagger UI

Testes executados em `http://127.0.0.1:5000/apidocs/` com o servidor recém-iniciado.

## Passo 1 — Listar sem registros
- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP `200` e array vazio `[]`.
- **Status e resultado observados:** HTTP `200`, resposta `[]`.
- **Resultado:** Sucesso.

## Passo 2 — Cadastrar dois chamados diferentes
- **Operação executada:** `POST /chamados` (1º chamado)
- **JSON enviado:**
```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```
- **Resultado esperado:** HTTP `201`, ID gerado e `status` igual a `"aberto"`.
- **Status e resultado observados:** HTTP `201`, retornado objeto com `"id": 1` e `"status": "aberto"`.
- **Resultado:** Sucesso.

- **Operação executada:** `POST /chamados` (2º chamado)
- **JSON enviado:**
```json
{
  "titulo": "Erro no acesso ao sistema",
  "descricao": "Usuário não consegue autenticar no portal acadêmico.",
  "solicitante": "Carlos",
  "prioridade": "alta"
}
```
- **Resultado esperado:** HTTP `201`, ID distinto do primeiro e `status` igual a `"aberto"`.
- **Status e resultado observados:** HTTP `201`, retornado objeto com `"id": 2` e `"status": "aberto"`.
- **Resultado:** Sucesso.

## Passo 3 — Listar os chamados
- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP `200` com os dois registros cadastrados.
- **Status e resultado observados:** HTTP `200`, array contendo os chamados de IDs `1` e `2`.
- **Resultado:** Sucesso.

## Passo 4 — Consultar cada chamado pelo ID
- **Operação executada:** `GET /chamados/1` e `GET /chamados/2`
- **Resultado esperado:** HTTP `200` e os dados correspondentes a cada chamado.
- **Status e resultado observados:** HTTP `200` em ambas as consultas, retornando os dados exatos dos IDs `1` e `2`.
- **Resultado:** Sucesso.

## Passo 5 — Atualizar o primeiro chamado
- **Operação executada:** `PUT /chamados/1`
- **JSON enviado:**
```json
{
  "titulo": "Impressora em manutenção",
  "descricao": "Cabo de rede substituído, aguardando teste de impressão.",
  "solicitante": "Ana",
  "status": "em_andamento",
  "prioridade": "alta"
}
```
- **Resultado esperado:** HTTP `200`, mesmo ID (`1`) e campos atualizados.
- **Status e resultado observados:** HTTP `200`, retornado chamado com `"id": 1`, `"status": "em_andamento"`, `"prioridade": "alta"` e demais campos atualizados.
- **Resultado:** Sucesso.

## Passo 6 — Consultar os dois chamados novamente
- **Operação executada:** `GET /chamados/1` e `GET /chamados/2`
- **Resultado esperado:** Primeiro chamado atualizado e segundo preservado sem alterações.
- **Status e resultado observados:** HTTP `200` em ambos; ID `1` com os dados atualizados e ID `2` intacto.
- **Resultado:** Sucesso.

## Passo 7 — Excluir o primeiro chamado
- **Operação executada:** `DELETE /chamados/1`
- **Resultado esperado:** HTTP `204`, sem corpo na resposta.
- **Status e resultado observados:** HTTP `204`, corpo vazio.
- **Resultado:** Sucesso.

## Passo 8 — Consultar o chamado excluído
- **Operação executada:** `GET /chamados/1`
- **Resultado esperado:** HTTP `404` e mensagem JSON informando que não foi encontrado.
- **Status e resultado observados:** HTTP `404`, resposta `{"mensagem": "Chamado não encontrado"}`.
- **Resultado:** Sucesso.

## Passo 9 — Listar novamente
- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP `200` contendo apenas o segundo chamado.
- **Status e resultado observados:** HTTP `200`, array contendo apenas o chamado de ID `2`.
- **Resultado:** Sucesso.

## Passo 10 — Atualizar e excluir um ID inexistente
- **Operação executada:** `PUT /chamados/99`
- **JSON enviado:**
```json
{
  "titulo": "Teste inexistente",
  "descricao": "Tentativa de atualização em ID inexistente.",
  "solicitante": "Robson",
  "status": "aberto",
  "prioridade": "baixa"
}
```
- **Resultado esperado:** HTTP `404` sem alterar os registros existentes.
- **Status e resultado observados:** HTTP `404`, resposta `{"mensagem": "Chamado não encontrado"}`.
- **Resultado:** Sucesso.

- **Operação executada:** `DELETE /chamados/99`
- **Resultado esperado:** HTTP `404` sem alterar os registros existentes.
- **Status e resultado observados:** HTTP `404`, resposta `{"mensagem": "Chamado não encontrado"}`. Chamado de ID `2` permaneceu preservado.
- **Resultado:** Sucesso.