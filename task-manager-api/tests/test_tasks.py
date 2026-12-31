from fastapi.testclient import TestClient

from task_manager_api.main import app

client = TestClient(app)


def test_busca_tarefa_por_id():
    response = client.get("/tasks/1")

    assert response.status_code == 200
    assert response.json()["id"] == 1
    assert response.json()["title"] == "Estudar Python"
    assert response.json()["description"] == "Praticar funções e OOP"


def test_busca_tarefa_inexistente():
    response = client.get("/tasks/999")
    data = response.json()
    assert response.status_code == 404
    assert data["detail"] == "Tarefa não encontrada"


def test_criacao_tarefa():
    response = client.post(
        "/tasks",
        json={"title": "Estudar testes"},
    )

    data = response.json()

    assert response.status_code == 201
    assert data["title"] == "Estudar testes"