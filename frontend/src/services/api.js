const BASE_URL = "http://localhost:8000";

export async function resolverConsulta(consulta, topK = 3) {
  const res = await fetch(`${BASE_URL}/agente/resolver`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ consulta, top_k: topK }),
  });
  return res.json();
}

// TAREA F5: aquí faltará una función para consumir GET /agente/herramientas
// (el endpoint que creas en la tarea B4).
