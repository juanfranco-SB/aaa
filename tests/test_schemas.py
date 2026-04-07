"""
Tests unitarios para backend/schemas.py
"""

import pytest
from pydantic import ValidationError

from backend.schemas import ALLOWED_SESSION_IDS, VoteRequest, VoteResponse


class TestVoteRequestEmail:
    """Pruebas del campo email."""

    def test_email_valido(self):
        req = VoteRequest(email="usuario@ejemplo.com", sesiones=["ia-productividad"])
        assert req.email == "usuario@ejemplo.com"

    def test_email_invalido_lanza_error(self):
        with pytest.raises(ValidationError):
            VoteRequest(email="no-es-un-email", sesiones=["ia-productividad"])

    def test_email_vacio_lanza_error(self):
        with pytest.raises(ValidationError):
            VoteRequest(email="", sesiones=["ia-productividad"])


class TestVoteRequestSesiones:
    """Pruebas del campo sesiones."""

    def test_sesion_valida_unica(self):
        req = VoteRequest(email="a@b.com", sesiones=["ia-productividad"])
        assert req.sesiones == ["ia-productividad"]

    def test_multiples_sesiones_validas(self):
        sesiones = ["ia-productividad", "ia-marketing", "ia-ventas"]
        req = VoteRequest(email="a@b.com", sesiones=sesiones)
        assert req.sesiones == sesiones

    def test_todas_las_sesiones_permitidas(self):
        """Verifica que todas las sesiones del catálogo son aceptadas."""
        for sesion in ALLOWED_SESSION_IDS:
            req = VoteRequest(email="a@b.com", sesiones=[sesion])
            assert sesion in req.sesiones

    def test_sesion_invalida_lanza_error(self):
        with pytest.raises(ValidationError, match="no son válidas"):
            VoteRequest(email="a@b.com", sesiones=["sesion-inexistente"])

    def test_lista_vacia_lanza_error(self):
        with pytest.raises(ValidationError):
            VoteRequest(email="a@b.com", sesiones=[])

    def test_duplicados_se_eliminan_preservando_orden(self):
        sesiones = ["ia-productividad", "ia-marketing", "ia-productividad"]
        req = VoteRequest(email="a@b.com", sesiones=sesiones)
        assert req.sesiones == ["ia-productividad", "ia-marketing"]

    def test_mezcla_validas_e_invalidas_lanza_error(self):
        with pytest.raises(ValidationError):
            VoteRequest(email="a@b.com", sesiones=["ia-productividad", "falsa"])


class TestVoteResponse:
    """Pruebas del modelo de respuesta."""

    def test_respuesta_por_defecto(self):
        resp = VoteResponse()
        assert resp.ok is True
        assert "correctamente" in resp.message.lower()

    def test_respuesta_personalizada(self):
        resp = VoteResponse(ok=False, message="Error")
        assert resp.ok is False


class TestAllowedSessionIds:
    """Pruebas del catálogo de sesiones."""

    def test_catalogo_no_vacio(self):
        assert len(ALLOWED_SESSION_IDS) > 0

    def test_sesiones_conocidas_en_catalogo(self):
        expected = {
            "ia-productividad",
            "prompt-engineering-avanzado",
            "automatizacion-agentes",
            "ia-analisis-datos",
            "chatbots-inteligentes",
            "ia-marketing",
            "ia-ventas",
            "ia-excel-sheets",
            "ia-rrhh",
            "ia-atencion-cliente",
            "creacion-apps-ia",
            "ia-emprendedores",
            "ia-generativa-contenido",
            "ia-toma-decisiones",
            "automatizacion-nocode-ia",
            "casos-uso-reales-ia",
        }
        assert expected == ALLOWED_SESSION_IDS
