export default function ListaHerramientas({ herramientas }) {
  if (!herramientas || herramientas.length === 0) {
    return <p>Sin candidatas.</p>;
  }

  return (
    <ul>
      {/* TAREA F1: este map no tiene 'key', React lanza un warning en consola. */}
      {herramientas.map((nombre) => (
        <li>{nombre}</li>
      ))}
    </ul>
  );
}
