# Sistema de Tarefas

API REST para gerenciar tarefas, feita com **Python**, **Flask** e **SQLite**, com testes automatizados, Docker e pipeline de CI/CD.

## Rotas

| Método | Rota | O que faz |
|---|---|---|
| GET | `/tarefas` | Lista as tarefas |
| POST | `/tarefas` | Cria uma tarefa |
| PATCH | `/tarefas/<id>` | Marca como feita ou não feita |
| DELETE | `/tarefas/<id>` | Exclui uma tarefa |
| GET | `/health` | Informa se a API está no ar |

## Como rodar

```bash
pip install -r requirements.txt
python app.py
```

Ou com Docker:

```bash
docker build -t sistema-tarefas .
docker run -p 5000:5000 sistema-tarefas
```

A API fica em `http://localhost:5000`. No Docker, as tarefas são perdidas quando o contêiner é removido.

## Exemplo

```bash
curl -X POST http://localhost:5000/tarefas \
  -H "Content-Type: application/json" \
  -d '{"tarefa": "Estudar DevOps"}'
```

```json
{"feita": false, "id": 1, "tarefa": "Estudar DevOps"}
```

## Testes

```bash
python -m pytest -v
```

## CI/CD

- **GitHub Actions:** roda os testes a cada push na `main` e a cada pull request.
- **GitLab CI:** roda os testes, gera a imagem Docker e a envia para o Docker Hub. A etapa de deploy é uma simulação.

O GitLab precisa das variáveis `DOCKER_HUB_USER` e `DOCKER_HUB_PASSWORD`.
