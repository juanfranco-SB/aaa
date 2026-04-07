"""
Tests de integración para el endpoint POST /api/vote.
Mockea la función append_vote_row para no depender de Google Sheets.
"""

import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock

from main import app

client = TestClient(app)

VALID_PAYLOAD = {
    "email": "test@gymia.com",
    "sesiones": ["ia-productividad", "ia-marketing"],
}


class TestHealthEndpoint:
    def test_health_ok(self):
        resp = client.get("/health")
        assert resp.status_code == 200
        assert resp.json() == {"status": "ok"}


class TestVoteEndpoint:
    """Pruebas del endpoint POST /api/vote con mock de Google Sheets."""

    @patch("backend.routes.vote.append_vote_row")
    def test_voto_exitoso(self, mock_append):
        mock_append.return_value = None
        resp = client.post("/api/vote", json=VALID_PAYLOAD)
        assert resp.status_code == 200
        data = resp.json()
        assert data["ok"] is True
        mock_append.assert_called_once_with(
            "test@gymia.com", ["ia-productividad", "ia-marketing"]
        )

    @patch("backend.routes.vote.append_vote_row")
    def test_voto_con_una_sesion(self, mock_append):
        mock_append.return_value = None
        payload = {"email": "user@test.com", "sesiones": ["ia-ventas"]}
        resp = client.post("/api/vote", json=payload)
        assert resp.status_code == 200
        assert resp.json()["ok"] is True

    @patch("backend.routes.vote.append_vote_row")
    def test_voto_con_todas_las_sesiones(self, mock_append):
        mock_append.return_value = None
        todas = [
            "ia-productividad", "prompt-engineering-avanzado",
            "automatizacion-agentes", "ia-analisis-datos",
            "chatbots-inteligentes", "ia-marketing", "ia-ventas",
            "ia-excel-sheets", "ia-rrhh", "ia-atencion-cliente",
            "creacion-apps-ia", "ia-emprendedores", "ia-generativa-contenido",
            "ia-toma-decisiones", "automatizacion-nocode-ia", "casos-uso-reales-ia",
        ]
        payload = {"email": "all@gymia.com", "sesiones": todas}
        resp = client.post("/api/vote", json=payload)
        assert resp.status_code == 200

    def test_email_invalido_retorna_422(self):
        payload = {"email": "no-es-email", "sesiones": ["ia-productividad"]}
        resp = client.post("/api/vote", json=payload)
        assert resp.status_code == 422

    def test_sesion_invalida_retorna_422(self):
        payload = {"email": "a@b.com", "sesiones": ["sesion-falsa"]}
        resp = client.post("/api/vote", json=payload)
        assert resp.status_code == 422

    def test_sesiones_vacias_retorna_422(self):
        payload = {"email": "a@b.com", "sesiones": []}
        resp = client.post("/api/vote", json=payload)
        assert resp.status_code == 422

    def test_cuerpo_vacio_retorna_422(self):
        resp = client.post("/api/vote", json={})
        assert resp.status_code == 422

    def test_falta_email_retorna_422(self):
        resp = client.post("/api/vote", json={"sesiones": ["ia-productividad"]})
        assert resp.status_code == 422

    def test_falta_sesiones_retorna_422(self):
        resp = client.post("/api/vote", json={"email": "a@b.com"})
        assert resp.status_code == 422

    @patch("backend.routes.vote.append_vote_row", side_effect=RuntimeError("Sheets error"))
    def test_error_sheets_retorna_502(self, mock_append):
        resp = client.post("/api/vote", json=VALID_PAYLOAD)
        assert resp.status_code == 502
        assert "guardar" in resp.json()["detail"].lower()

    @patch("backend.routes.vote.append_vote_row")
    def test_duplicados_en_sesiones_se_deduplican(self, mock_append):
        mock_append.return_value = None
        payload = {
            "email": "x@x.com",
            "sesiones": ["ia-marketing", "ia-marketing", "ia-ventas"],
        }
        resp = client.post("/api/vote", json=payload)
        assert resp.status_code == 200
        _, sesiones_llamadas = mock_append.call_args[0]
        assert sesiones_llamadas == ["ia-marketing", "ia-ventas"]
