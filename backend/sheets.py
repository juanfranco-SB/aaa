import json
import logging
import os
from datetime import datetime, timezone

import gspread
from google.cloud import secretmanager
from google.oauth2.service_account import Credentials

logger = logging.getLogger(__name__)

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
    "https://www.googleapis.com/auth/drive.file",
]


def _load_service_account_info() -> dict:
    path = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
    if path and os.path.isfile(path):
        with open(path, encoding="utf-8") as f:
            return json.load(f)

    raw = os.getenv("CREDENTIALS_JSON")
    if raw:
        return json.loads(raw)

    resource = os.getenv("CREDS_SECRET_RESOURCE", "").strip()
    if not resource:
        raise RuntimeError(
            "Falta configuración de credenciales: define CREDS_SECRET_RESOURCE, "
            "CREDENTIALS_JSON o GOOGLE_APPLICATION_CREDENTIALS"
        )

    client = secretmanager.SecretManagerServiceClient()
    response = client.access_secret_version(name=resource)
    return json.loads(response.payload.data.decode("UTF-8"))


def append_vote_row(email: str, sesiones: list[str]) -> None:
    spread_id = os.getenv("SPREADSHEET_ID", "").strip()
    if not spread_id:
        raise RuntimeError("SPREADSHEET_ID no está configurado")

    ws_name = os.getenv("WORKSHEET_NAME", "Hoja 1").strip() or "Hoja 1"

    info = _load_service_account_info()
    credentials = Credentials.from_service_account_info(info, scopes=SCOPES)
    gc = gspread.authorize(credentials)

    sheet = gc.open_by_key(spread_id)
    worksheet = sheet.worksheet(ws_name)

    ts = datetime.now(timezone.utc).isoformat()
    row = [ts, email, ",".join(sesiones), str(len(sesiones))]
    worksheet.append_row(row, value_input_option="USER_ENTERED")
    logger.info("Vote appended for %s (%d sessions)", email, len(sesiones))
