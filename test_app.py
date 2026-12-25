import pytest

from app import criar_app


@pytest.fixture
def client(tmp_path):
    # Cada teste usa um banco novo e vazio.
    return criar_app(str(tmp_path / "teste.db")).test_client()


def test_home(client):
    assert client.get("/").status_code == 200


def test_health(client):
    resposta = client.get("/health")
    assert resposta.status_code == 200
    assert resposta.get_json()["status"] == "OK"


def test_lista_comeca_vazia(client):
    assert client.get("/tarefas").get_json() == []


def test_criar_e_listar(client):
    resposta = client.post("/tarefas", json={"tarefa": "Estudar DevOps"})
    assert resposta.status_code == 201
    esperado = {"id": 1, "tarefa": "Estudar DevOps", "feita": False}
    assert resposta.get_json() == esperado
    assert client.get("/tarefas").get_json() == [esperado]


@pytest.mark.parametrize("corpo", [{}, {"tarefa": "  "}, {"tarefa": 5}, []])
def test_criar_com_dados_invalidos(client, corpo):
    assert client.post("/tarefas", json=corpo).status_code == 400


def test_concluir(client):
    client.post("/tarefas", json={"tarefa": "Estudar DevOps"})
    resposta = client.patch("/tarefas/1", json={"feita": True})
    assert resposta.status_code == 200
    assert client.get("/tarefas").get_json()[0]["feita"] is True


def test_concluir_com_valor_invalido(client):
    client.post("/tarefas", json={"tarefa": "Estudar DevOps"})
    assert client.patch("/tarefas/1", json={"feita": "sim"}).status_code == 400


def test_excluir(client):
    client.post("/tarefas", json={"tarefa": "Estudar DevOps"})
    assert client.delete("/tarefas/1").status_code == 204
    assert client.get("/tarefas").get_json() == []


def test_tarefa_inexistente(client):
    assert client.patch("/tarefas/99", json={"feita": True}).status_code == 404
    assert client.delete("/tarefas/99").status_code == 404
