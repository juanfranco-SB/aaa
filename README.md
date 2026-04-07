# ms-act-GymIA-landing

Landing para **validar demanda** de un programa de formación en IA: el usuario vota sesiones y deja su correo en lista de espera. Los datos se guardan en **Google Sheets**. Un solo despliegue: **React (Vite)** + **FastAPI** en el mismo contenedor, pensado para **Cloud Run**.

## Stack

- **Frontend:** React 18, TypeScript, Vite, Tailwind CSS, Lucide React  
- **Backend:** FastAPI, Uvicorn  
- **Datos:** Google Sheets (vía `gspread` + credenciales JSON de cuenta de servicio)  
- **Credenciales en GCP:** Secret Manager (`CREDS_SECRET_RESOURCE`) o variables locales (ver abajo)  
- **Contenedor:** Docker (multi-stage: Node 18 build → Python 3.11 runtime)  
- **CI/CD:** Cloud Build (`cloudbuild.yaml`)

## Estructura del repo

```
GymIA/
├── frontend/          # SPA React
├── backend/           # Esquemas, rutas, integración Sheets
├── main.py            # FastAPI: /api, estáticos desde frontend/dist
├── requirements.txt
├── Dockerfile
├── cloudbuild.yaml
└── README.md
```

## Variables de entorno

| Variable | Descripción |
|----------|-------------|
| `SPREADSHEET_ID` | ID del Google Spreadsheet |
| `WORKSHEET_NAME` | Nombre de la pestaña (ej. `Hoja 1`) |
| `CREDS_SECRET_RESOURCE` | Ruta completa del secreto en Secret Manager (versión `latest`) |
| `GOOGLE_APPLICATION_CREDENTIALS` | *(local)* Ruta a un JSON de cuenta de servicio |
| `CREDENTIALS_JSON` | *(local alternativo)* JSON del SA en una variable de entorno |

La cuenta de servicio del JSON debe tener acceso a la hoja (compartir el spreadsheet con su email `…@….iam.gserviceaccount.com`). La cuenta de ejecución de **Cloud Run** debe poder leer el secreto en Secret Manager.

## Desarrollo local

### Opción A — Front en Vite + API en Uvicorn (recomendada)

1. **Backend** (raíz del repo):

   ```bash
   pip install -r requirements.txt
   cd frontend && npm install && npm run build && cd ..
   uvicorn main:app --reload --host 127.0.0.1 --port 8000
   ```

   En Windows, si el puerto **8080** da error (`WinError 10013`), usa **8000** como arriba.

2. **Frontend:**

   ```bash
   cd frontend
   npm install
   npm run dev
   ```

   Abre la URL que muestre Vite (suele ser `http://localhost:5173`). Las peticiones a `/api` se proxifican a `http://127.0.0.1:8000` por defecto. Para otro puerto del API, crea `frontend/.env.local`:

   ```env
   GYMIA_API_PROXY=http://127.0.0.1:8080
   ```

Sin credenciales de Google, el formulario y la validación funcionan; **`POST /api/vote`** responderá error al escribir en Sheets hasta configurar credenciales y `SPREADSHEET_ID`.

### Opción B — Solo Uvicorn (como en producción)

Tras `npm run build` en `frontend`:

```bash
uvicorn main:app --host 127.0.0.1 --port 8080
```

Abre `http://127.0.0.1:8080` (API + estáticos).

## API

- `GET /health` — comprobación de vida  
- `POST /api/vote` — cuerpo JSON:

  ```json
  {
    "email": "usuario@example.com",
    "sesiones": ["ia-productividad", "ia-marketing"]
  }
  ```

  Los valores de `sesiones` deben ser los IDs definidos en el backend (`backend/schemas.py`).

- Documentación interactiva: `/docs`

## Google Sheets

1. Primera fila manual en la hoja: por ejemplo `timestamp`, `email`, `sesiones`, `total`.  
2. Cada voto añade una fila: ISO timestamp, email, sesiones separadas por comas, número de sesiones.

## Docker

Desde la raíz del repo:

```bash
docker build -t ms-act-gymia-landing:local .
docker run --rm -p 8080:8080 \
  -e SPREADSHEET_ID=... \
  -e WORKSHEET_NAME="Hoja 1" \
  -e GOOGLE_APPLICATION_CREDENTIALS=/secrets/sa.json \
  -v /ruta/local/sa.json:/secrets/sa.json:ro \
  ms-act-gymia-landing:local
```

(Ajusta credenciales según tu entorno.)

## Cloud Build y Cloud Run

El nombre comercial del proyecto es **ms-act-GymIA-landing**. En **Cloud Run** y **Artifact Registry** el identificador del servicio/imagen es **`ms-act-gymia-landing`** (minúsculas, requisito de GCP).

```bash
gcloud builds submit --config cloudbuild.yaml
```

Revisa en `cloudbuild.yaml` región, repositorio de artefactos, IDs de spreadsheet y recurso del secreto. La cuenta de servicio de Cloud Run debe tener rol para leer el secreto y el JSON dentro debe poder editar la hoja.

## Nombre del paquete npm

En `frontend/package.json`, el campo `name` es `ms-act-gymia-landing` (convención npm en minúsculas). La descripción del paquete indica **ms-act-GymIA-landing**.
