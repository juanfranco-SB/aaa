"""
Script de llenado de Google Sheets con datos de prueba.

Uso:
    python scripts/seed_sheets.py

Requiere las mismas variables de entorno que la app:
  - SPREADSHEET_ID
  - WORKSHEET_NAME  (opcional, default "Hoja 1")
  - GOOGLE_APPLICATION_CREDENTIALS  o  CREDENTIALS_JSON  o  CREDS_SECRET_RESOURCE

El script inserta N filas con correos y selecciones de sesiones variadas
para simular votos reales.
"""

import os
import sys
import random
import time
from pathlib import Path

# Asegurar que el raíz del proyecto esté en el path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from backend.schemas import ALLOWED_SESSION_IDS
from backend.sheets import append_vote_row

# ─── Configuración del seed ────────────────────────────────────────────────
TOTAL_FILAS = 20          # cantidad de filas a insertar
PAUSA_SEGUNDOS = 0.5      # pausa entre cada append (evita rate-limit)
SEED_RANDOM = 42          # reproducibilidad

# Correos de prueba ficticios
EMAILS_PRUEBA = [
    "ana.garcia@gymia-test.com",
    "carlos.lopez@gymia-test.com",
    "maria.hernandez@gymia-test.com",
    "jose.martinez@gymia-test.com",
    "laura.rodriguez@gymia-test.com",
    "pedro.sanchez@gymia-test.com",
    "sofia.gonzalez@gymia-test.com",
    "miguel.perez@gymia-test.com",
    "elena.ramirez@gymia-test.com",
    "diego.torres@gymia-test.com",
    "isabela.flores@gymia-test.com",
    "andres.rivera@gymia-test.com",
    "valentina.castro@gymia-test.com",
    "sebastian.ortiz@gymia-test.com",
    "camila.morales@gymia-test.com",
    "nicolas.gutierrez@gymia-test.com",
    "paula.jimenez@gymia-test.com",
    "alejandro.vargas@gymia-test.com",
    "daniela.reyes@gymia-test.com",
    "gabriel.mendoza@gymia-test.com",
]

ALL_SESSIONS = sorted(ALLOWED_SESSION_IDS)


def generate_test_rows(n: int, seed: int = SEED_RANDOM) -> list[tuple[str, list[str]]]:
    """Genera n filas (email, sesiones) con datos variados y reproducibles."""
    random.seed(seed)
    rows = []
    for i in range(n):
        email = EMAILS_PRUEBA[i % len(EMAILS_PRUEBA)]
        # Selección aleatoria: entre 1 y 5 sesiones sin repetir
        k = random.randint(1, min(5, len(ALL_SESSIONS)))
        sesiones = random.sample(ALL_SESSIONS, k)
        rows.append((email, sesiones))
    return rows


def main():
    spread_id = os.getenv("SPREADSHEET_ID", "").strip()
    if not spread_id:
        print("❌  ERROR: La variable de entorno SPREADSHEET_ID no está configurada.")
        print("   Ejemplo: set SPREADSHEET_ID=tu_spreadsheet_id_aqui")
        sys.exit(1)

    ws_name = os.getenv("WORKSHEET_NAME", "Hoja 1").strip() or "Hoja 1"

    print(f"📊  Spreadsheet ID : {spread_id}")
    print(f"📋  Hoja           : {ws_name}")
    print(f"📝  Filas a insertar: {TOTAL_FILAS}")
    print("-" * 55)

    rows = generate_test_rows(TOTAL_FILAS)

    for idx, (email, sesiones) in enumerate(rows, start=1):
        try:
            append_vote_row(email, sesiones)
            sesiones_str = ", ".join(sesiones)
            print(f"  [{idx:02d}/{TOTAL_FILAS}] ✅  {email} → {sesiones_str}")
        except Exception as exc:
            print(f"  [{idx:02d}/{TOTAL_FILAS}] ❌  {email} → ERROR: {exc}")

        if idx < TOTAL_FILAS:
            time.sleep(PAUSA_SEGUNDOS)

    print("-" * 55)
    print(f"✅  Seed completado. Se insertaron {TOTAL_FILAS} filas en '{ws_name}'.")


if __name__ == "__main__":
    main()
