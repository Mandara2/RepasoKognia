import { useState } from "react";
import { resolverConsulta } from "./services/api";
import ListaHerramientas from "./components/ListaHerramientas";

export default function App() {
  const [consulta, setConsulta] = useState("");
  const [respuesta, setRespuesta] = useState(null);

  const buscar = async () => {
    const data = await resolverConsulta(consulta);
    setRespuesta(data);
  };

  return (
    <div style={{ padding: 24, fontFamily: "sans-serif", maxWidth: 600 }}>
      <h1>Agente de Herramientas</h1>

      <input
        value={consulta}
        onChange={(e) => setConsulta(e.target.value)}
        placeholder="Ej: quiero ver una factura"
        style={{ width: "100%", padding: 8 }}
      />

      {/* TAREA F2: este botón no llama a nada al hacer click. Conéctalo a buscar(). */}
      <button style={{ marginTop: 8, padding: 8 }}>Resolver</button>

      {/* TAREA F3: no hay indicador de carga mientras se espera el backend. */}

      {respuesta && (
        <div style={{ marginTop: 24 }}>
          {/* TAREA F4: si herramienta_elegida es null, esto queda vacío.
              Mostrar un mensaje amable en ese caso. */}
          <h3>Elegida: {respuesta.herramienta_elegida}</h3>
          <p>Candidatas:</p>
          <ListaHerramientas herramientas={respuesta.candidatas} />
        </div>
      )}

      {/* TAREA F5: agregar un panel lateral que liste TODAS las herramientas
          disponibles, usando el endpoint GET /agente/herramientas (tarea B4). */}
    </div>
  );
}
