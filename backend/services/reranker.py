from models import Herramienta


def rerankear(herramientas: list[Herramienta], top_k: int) -> list[Herramienta]:
    # TAREA B1: reverse=False ordena de menor a mayor, deja lo menos relevante
    # arriba. Debería quedar lo de score MÁS ALTO primero.
    ordenadas = sorted(herramientas, key=lambda h: h.score, reverse=False)
    return ordenadas[:top_k]
