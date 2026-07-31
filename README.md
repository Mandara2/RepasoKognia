# Repo B — Práctica de cambios dirigidos con IA (full stack)

Proyecto full stack de un **agente que recupera herramientas** (retrieve + rerank)
con backend FastAPI y frontend React. El código FUNCIONA, pero está incompleto y
tiene cosas por mejorar.

**Este ejercicio NO es de detectar bugs.** Es de practicar el flujo del viernes:
recibes TAREAS (como tickets), y las resuelves **dirigiendo a la IA** (extensión
de Claude en VS Code) y revisando cada cambio antes de aceptarlo.

## Cómo practicar (simula la prueba real)
1. `git init` y commit inicial ANTES de empezar (tu red de seguridad).
2. Levanta backend y frontend (ver abajo) y compruébalos funcionando.
3. Toma UNA tarea a la vez. Para cada una:
   - Escríbele a la IA una petición CON CONTEXTO y ALCANCE ACOTADO
     (archivo, comportamiento esperado, estilo a seguir).
   - Revisa el diff (panel + `git diff`) antes de aceptar.
   - Corre el código y verifica que la tarea quedó resuelta.
   - Commit pequeño con mensaje claro.
   - Narra en voz alta qué le pediste, qué te devolvió y por qué lo aceptas o no.
4. Cronométrate: date ~40 min para hacer 3-4 tareas, como en la prueba.

## Cómo levantar

Backend:
```bash
cd backend
python -m venv venv
source venv/Scripts/activate   # Git Bash en Windows
pip install fastapi "uvicorn[standard]"
uvicorn main:app --reload
```

Frontend:
```bash
cd frontend
npm install
npm run dev
```

---

## TAREAS — BACKEND (Python / FastAPI)

**B1 (corrección).** El reranker en `services/reranker.py` está ordenando las
herramientas de MENOR a mayor relevancia, así que devuelve primero las menos
útiles. Corrige el orden para que las más relevantes queden arriba.

**B2 (corrección).** En `services/recuperador.py`, el filtro por umbral usa el
operador equivocado y descarta justo las herramientas relevantes. Ajústalo para
que DEJE PASAR las que superan el umbral mínimo.

**B3 (agregación).** En `routers/agente.py`, si no se encuentra ninguna
herramienta relevante, el endpoint revienta. Maneja ese caso devolviendo una
respuesta limpia (`herramienta_elegida = null` y lista de candidatas vacía),
sin error 500.

**B4 (agregación).** Agrega un endpoint `GET /agente/herramientas` que devuelva
el catálogo completo de herramientas disponibles (nombre y descripción), sin
scores. Sigue el estilo de los endpoints existentes.

**B5 (mejora).** El `top_k` que llega en la petición no se valida. Si alguien
manda `top_k = 0` o negativo, la respuesta queda vacía o rara. Agrega validación
para que `top_k` sea como mínimo 1.

---

## TAREAS — FRONTEND (React)

**F1 (corrección).** En `src/components/ListaHerramientas.jsx`, el `.map()` que
pinta la lista no tiene `key`, y React lanza un warning. Agrégalo usando el
nombre de la herramienta.

**F2 (agregación).** En `src/App.jsx`, hay un input para escribir la consulta
pero al presionar el botón "Resolver" no pasa nada: falta conectar el `onClick`
a la función que llama al backend. Conéctalo.

**F3 (agregación).** No se muestra ningún estado de carga. Mientras se espera la
respuesta del backend, muestra un texto "Cargando..." y deshabilita el botón.

**F4 (mejora).** Si el backend responde que no hay herramienta elegida
(`herramienta_elegida` es null), muestra un mensaje amable tipo "No se encontró
una herramienta para tu consulta" en vez de dejar la sección vacía.

**F5 (agregación).** Usa el endpoint nuevo `GET /agente/herramientas` (tarea B4)
para mostrar, al cargar la página, la lista de todas las herramientas
disponibles en un panel lateral.

---

Cuando termines (o cuando lleves varias), mándame qué le pediste a la IA para
cada tarea y cómo revisaste los cambios. Te doy feedback sobre tus prompts y tu
proceso de revisión — que es exactamente lo que evalúan el viernes.
