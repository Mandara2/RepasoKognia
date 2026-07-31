from models import Herramienta

CATALOGO = [
    Herramienta(nombre="enviar_email", descripcion="enviar correos a clientes"),
    Herramienta(nombre="crear_ticket", descripcion="abrir un ticket de soporte"),
    Herramienta(nombre="consultar_factura", descripcion="ver facturas y cobros de clientes"),
    Herramienta(nombre="agendar_cita", descripcion="programar una cita o reunion"),
    Herramienta(nombre="buscar_producto", descripcion="buscar productos en el catalogo"),
]

UMBRAL_MINIMO = 0.15


def _similitud(consulta: str, descripcion: str) -> float:
    palabras = consulta.lower().split()
    if not palabras:
        return 0.0
    aciertos = sum(1 for p in palabras if p in descripcion.lower())
    return aciertos / len(palabras)


def recuperar(consulta: str) -> list[Herramienta]:
    candidatos = []
    for h in CATALOGO:
        h.score = _similitud(consulta, h.descripcion)
        # TAREA B2: este filtro deja pasar las de score BAJO (operador al revés).
        # Debería quedarse con las que superan el umbral.
        if h.score < UMBRAL_MINIMO:
            candidatos.append(h)
    return candidatos
