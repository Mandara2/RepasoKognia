from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routers import agente

app = FastAPI(title="Agente con recuperación de herramientas")

# CORS abierto para desarrollo (permite que el frontend en localhost conecte).
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(agente.router)


@app.get("/")
def raiz():
    return {"servicio": "agente", "estado": "ok"}
