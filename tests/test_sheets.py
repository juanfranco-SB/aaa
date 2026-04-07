"""
Tests unitarios para backend/sheets.py
Mockea gspread y google-auth para no requerir credenciales reales.
"""

import json
import os
import pytest
from unittest.mock import MagicMock, patch, mock_open

from backend.sheets import _load_service_account_info, append_vote_row

FAKE_SA_INFO = {
    "type": "service_account",
    "project_id": "gymia-test",
    "private_key_id": "key123",
    "private_key": "-----BEGIN RSA PRIVATE KEY-----\nFAKE\n-----END RSA PRIVATE KEY-----\n",
    "client_email": "gymia-test@gymia-test.iam.gserviceaccount.com",
    "client_id": "123456",
    "auth_uri": "https://accounts.google.com/o/oauth2/auth",
    "token_uri": "https://oauth2.googleapis.com/token",
}


# ---------------------------------------------------------------------------
# Tests para _load_service_account_info
# ---------------------------------------------------------------------------

class TestLoadServiceAccountInfo:

    def test_carga_desde_archivo(self, tmp_path, monkeypatch):
        creds_file = tmp_path / "creds.json"
        creds_file.write_text(json.dumps(FAKE_SA_INFO), encoding="utf-8")
        monkeypatch.setenv("GOOGLE_APPLICATION_CREDENTIALS", str(creds_file))
        monkeypatch.delenv("CREDENTIALS_JSON", raising=False)
        monkeypatch.delenv("CREDS_SECRET_RESOURCE", raising=False)

        result = _load_service_account_info()
        assert result["project_id"] == "gymia-test"

    def test_carga_desde_variable_de_entorno(self, monkeypatch):
        monkeypatch.delenv("GOOGLE_APPLICATION_CREDENTIALS", raising=False)
        monkeypatch.setenv("CREDENTIALS_JSON", json.dumps(FAKE_SA_INFO))
        monkeypatch.delenv("CREDS_SECRET_RESOURCE", raising=False)

        result = _load_service_account_info()
        assert result["client_email"] == FAKE_SA_INFO["client_email"]

    def test_sin_credenciales_lanza_runtime_error(self, monkeypatch):
        monkeypatch.delenv("GOOGLE_APPLICATION_CREDENTIALS", raising=False)
        monkeypatch.delenv("CREDENTIALS_JSON", raising=False)
        monkeypatch.delenv("CREDS_SECRET_RESOURCE", raising=False)

        with pytest.raises(RuntimeError, match="Falta configuración de credenciales"):
            _load_service_account_info()

    def test_carga_desde_secret_manager(self, monkeypatch):
        monkeypatch.delenv("GOOGLE_APPLICATION_CREDENTIALS", raising=False)
        monkeypatch.delenv("CREDENTIALS_JSON", raising=False)
        monkeypatch.setenv("CREDS_SECRET_RESOURCE", "projects/123/secrets/creds/versions/latest")

        mock_client = MagicMock()
        mock_response = MagicMock()
        mock_response.payload.data = json.dumps(FAKE_SA_INFO).encode("UTF-8")
        mock_client.access_secret_version.return_value = mock_response

        with patch("backend.sheets.secretmanager.SecretManagerServiceClient", return_value=mock_client):
            result = _load_service_account_info()
        assert result["project_id"] == "gymia-test"


# ---------------------------------------------------------------------------
# Tests para append_vote_row
# ---------------------------------------------------------------------------

class TestAppendVoteRow:
    """Prueba append_vote_row con gspread completamente mockeado."""

    def _make_mocks(self):
        """Retorna todos los mocks necesarios para append_vote_row."""
        mock_worksheet = MagicMock()
        mock_sheet = MagicMock()
        mock_sheet.worksheet.return_value = mock_worksheet
        mock_gc = MagicMock()
        mock_gc.open_by_key.return_value = mock_sheet
        return mock_gc, mock_sheet, mock_worksheet

    @patch("backend.sheets._load_service_account_info", return_value=FAKE_SA_INFO)
    @patch("backend.sheets.Credentials.from_service_account_info")
    @patch("backend.sheets.gspread.authorize")
    def test_append_exitoso(self, mock_authorize, mock_creds, mock_load, monkeypatch):
        monkeypatch.setenv("SPREADSHEET_ID", "sheet-id-123")
        monkeypatch.setenv("WORKSHEET_NAME", "Hoja 1")

        mock_gc, mock_sheet, mock_worksheet = self._make_mocks()
        mock_authorize.return_value = mock_gc

        append_vote_row("test@gymia.com", ["ia-productividad", "ia-marketing"])

        mock_gc.open_by_key.assert_called_once_with("sheet-id-123")
        mock_sheet.worksheet.assert_called_once_with("Hoja 1")
        mock_worksheet.append_row.assert_called_once()

        row_arg = mock_worksheet.append_row.call_args[0][0]
        assert row_arg[1] == "test@gymia.com"
        assert row_arg[2] == "ia-productividad,ia-marketing"
        assert row_arg[3] == "2"

    @patch("backend.sheets._load_service_account_info", return_value=FAKE_SA_INFO)
    @patch("backend.sheets.Credentials.from_service_account_info")
    @patch("backend.sheets.gspread.authorize")
    def test_sin_spreadsheet_id_lanza_error(self, mock_authorize, mock_creds, mock_load, monkeypatch):
        monkeypatch.delenv("SPREADSHEET_ID", raising=False)

        with pytest.raises(RuntimeError, match="SPREADSHEET_ID"):
            append_vote_row("x@x.com", ["ia-ventas"])

    @patch("backend.sheets._load_service_account_info", return_value=FAKE_SA_INFO)
    @patch("backend.sheets.Credentials.from_service_account_info")
    @patch("backend.sheets.gspread.authorize")
    def test_worksheet_por_defecto_es_hoja1(self, mock_authorize, mock_creds, mock_load, monkeypatch):
        monkeypatch.setenv("SPREADSHEET_ID", "sheet-id-456")
        monkeypatch.delenv("WORKSHEET_NAME", raising=False)

        mock_gc, mock_sheet, mock_worksheet = self._make_mocks()
        mock_authorize.return_value = mock_gc

        append_vote_row("y@y.com", ["ia-rrhh"])

        mock_sheet.worksheet.assert_called_once_with("Hoja 1")

    @patch("backend.sheets._load_service_account_info", return_value=FAKE_SA_INFO)
    @patch("backend.sheets.Credentials.from_service_account_info")
    @patch("backend.sheets.gspread.authorize")
    def test_row_contiene_timestamp_iso(self, mock_authorize, mock_creds, mock_load, monkeypatch):
        monkeypatch.setenv("SPREADSHEET_ID", "sheet-id-789")
        monkeypatch.setenv("WORKSHEET_NAME", "Hoja 1")

        mock_gc, mock_sheet, mock_worksheet = self._make_mocks()
        mock_authorize.return_value = mock_gc

        append_vote_row("z@z.com", ["chatbots-inteligentes"])

        row_arg = mock_worksheet.append_row.call_args[0][0]
        # El primer elemento debe ser un timestamp ISO 8601 con timezone UTC
        assert "T" in row_arg[0]
        assert "+00:00" in row_arg[0] or "Z" in row_arg[0] or "00:00" in row_arg[0]
