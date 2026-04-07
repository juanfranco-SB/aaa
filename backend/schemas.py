from pydantic import BaseModel, EmailStr, Field, field_validator

ALLOWED_SESSION_IDS: frozenset[str] = frozenset(
    {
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
)


class VoteRequest(BaseModel):
    email: EmailStr
    sesiones: list[str] = Field(..., min_length=1)

    @field_validator("sesiones")
    @classmethod
    def validate_sesiones(cls, v: list[str]) -> list[str]:
        if not v:
            raise ValueError("Selecciona al menos una sesión")
        invalid = [s for s in v if s not in ALLOWED_SESSION_IDS]
        if invalid:
            raise ValueError("Una o más sesiones no son válidas")
        # dedupe preserving order
        seen: set[str] = set()
        out: list[str] = []
        for s in v:
            if s not in seen:
                seen.add(s)
                out.append(s)
        return out


class VoteResponse(BaseModel):
    ok: bool = True
    message: str = "Registro guardado correctamente."
