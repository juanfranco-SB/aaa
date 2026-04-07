import logging

from fastapi import APIRouter, HTTPException

from backend.schemas import VoteRequest, VoteResponse
from backend.sheets import append_vote_row

logger = logging.getLogger(__name__)

router = APIRouter()


@router.post("/vote", response_model=VoteResponse)
async def submit_vote(body: VoteRequest) -> VoteResponse:
    try:
        append_vote_row(body.email, body.sesiones)
    except Exception:
        logger.exception("Error al escribir en Google Sheets")
        raise HTTPException(
            status_code=502,
            detail="No se pudo guardar el registro. Inténtalo de nuevo más tarde.",
        ) from None
    return VoteResponse()
