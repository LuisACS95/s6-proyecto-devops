from pathlib import Path
import sys

# Permite importar app.py desde api/src durante las pruebas en GitHub Actions
SRC_DIR = Path(__file__).resolve().parent.parent / "src"
sys.path.insert(0, str(SRC_DIR))

from app import app  # noqa: E402


def test_health_endpoint():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 500
    data = response.get_json()
    assert data["status"] == "ok"


def test_documentos_endpoint():
    client = app.test_client()
    response = client.get("/api/documentos")
    assert response.status_code == 200
    data = response.get_json()
    assert data["total"] >= 1
    assert len(data["documentos"]) == data["total"]


def test_documentos_filtro_categoria():
    client = app.test_client()
    response = client.get("/api/documentos?categoria=Normativa")
    assert response.status_code == 200
    data = response.get_json()
    assert data["total"] == 1
    assert data["documentos"][0]["categoria"] == "Normativa"