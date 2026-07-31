from pydantic import BaseModel
from typing import Optional, List


class Herramienta(BaseModel):
    nombre: str
    descripcion: str
    score: float = 0.0


class PeticionAgente(BaseModel):
    consulta: str
    top_k: int = 3


class RespuestaAgente(BaseModel):
    herramienta_elegida: Optional[str] = None
    candidatas: List[str] = []
