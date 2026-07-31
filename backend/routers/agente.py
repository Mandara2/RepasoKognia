from fastapi import APIRouter

from models import PeticionAgente, RespuestaAgente
from services.recuperador import recuperar
from services.reranker import rerankear

router = APIRouter(prefix="/agente", tags=["agente"])


@router.post("/resolver", response_model=RespuestaAgente)
def resolver(peticion: PeticionAgente):
    # TAREA B5: top_k no se valida (podría llegar 0 o negativo).
    candidatos = recuperar(peticion.consulta)
    ranked = rerankear(candidatos, peticion.top_k)

    # TAREA B3: si 'ranked' está vacía, esta línea revienta con IndexError (500).
    elegida = ranked[0]

    return RespuestaAgente(
        herramienta_elegida=elegida.nombre,
        candidatas=[h.nombre for h in ranked],
    )

# TAREA B4: falta un endpoint GET /agente/herramientas que liste el catálogo.
