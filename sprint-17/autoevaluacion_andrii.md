# Autoevaluación y coevaluación · «La defensa»

## 1. Autoevaluación (cada persona, unos 5 minutos)

**Nombre:** Andrii

**Repaso rápido** (las mismas preguntas de la «Definition of Done» del README del sprint; contesta Sí / No / A medias):

| Pregunta | Mi respuesta |
|---|---|
| ¿Presentación de ≤ 12 diapositivas en PDF, con título-conclusión y una idea en cada una? | Sí |
| ¿El mensaje único está en una frase, en la diapositiva 1 y en el cierre? | Sí |
| ¿La pirámide y el arco narrativo están completos y **todas** las personas tienen turno? | Sí |
| ¿Demo probada el 11/12 y **plan B** en vídeo disponible? | Sí |
| ¿El ensayo general entra en el tiempo del turno? | Sí |
| ¿Tenemos 10 preguntas probables con respuesta (con datos) y **quién responde**? | Sí |
| ¿Todas las cifras coinciden con la memoria congelada? | Sí |
| ¿La recomendación es accionable y explicamos límites y riesgos? | Sí |

**Puntúate de 1 a 4** en cada criterio de la rúbrica:

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | 4 | Verifiqué los números del test por hoja (`300` fotos de `75` hojas, `284` enfermas y `16` sanas = `4` hojas) y la comparativa con `Vecinos_15` (`0,860`). | Incluir en reserva el detalle de cómo `particion_hojas.csv` evita compartir hojas entre train y test. |
| Reproducibilidad | 4 | Grabé con Fran el vídeo Plan B de 90 s siguiendo el README en Python 3.13 y verifiqué los `6` tests `pytest`. | Grabar también un breve clip mostrando la ejecución de `pytest -q` en terminal. |
| Análisis y comunicación al cliente | 3 | Expliqué la diferencia entre S15 (hoja recortada) y S16 (foto completa) con lenguaje sencillo sin entrar en nombres de funciones. | Simplificar aún más el subtítulo de la diapositiva 4 para que se lea de un vistazo. |
| IA responsable | 4 | Destaqué desde la diapositiva 4 que tener solo `4` hojas sanas en test obliga a tomar los resultados como orientativos. | Añadir una nota visual sobre la diferencia entre hojas de laboratorio (`PlantVillage`) y cultivo en exterior. |

**Rúbrica del proyecto · criterio I, «Defensa»** (15 de los 100 puntos; marca con ✔ el nivel que crees que alcanza **tu equipo**):

| Nivel | Qué se ve | Mi equipo |
|---|---|---|
| Insuficiente | No presenta todo el equipo o no responde | |
| Suficiente | Discurso correcto, demo con fallos | |
| Bueno | Relato claro, demo estable, respuestas sólidas | |
| Excelente | Además relato memorable para público no técnico, gestiona el tiempo y responde con datos | ✔ |

**Por qué (una frase):** Todo el equipo domina su bloque, las cifras están auditadas contra los arreglos del 11/12 y el hilo narrativo se entiende de principio a fin.

- **Lo que más me costó fue** resumir en dos diapositivas de 30 segundos por qué pasamos de `Vecinos_15` (`F1 = 0,860`) en S15 a medir la imagen completa en S16 (`F1_macro = 0,561`), **porque** había que explicar el cambio sin que pareciera un retroceso sino un paso hacia el uso real.
- **He usado IA para** ordenar la tabla comparativa de la diapositiva 5, **y lo que he comprobado a mano es** que las cifras de imágenes (`2.152`), test (`300` fotos / `75` hojas / `4` hojas sanas) y métricas (`0,860` vs. `0,561`) coinciden con `sprint-16/README.md`.

---

## 2. Coevaluación (durante las defensas, unos 10 minutos)

**Trabajo revisado de (persona o equipo):** Apertura y cierre del Equipo 5 Green (Miguel) · **Revisado por (yo):** Andrii

**¿Está lo que pide el reto?** Marca ✔ (sí), ✘ (no) o — (no procede).

| Entregable (nómbralo) | ¿Está y se entiende? | Comentario breve |
|---|---|---|
| Diapositivas 1, 2, 3 y 12 (`presentacion_defensa.pdf`) | ✔ | El mensaje único abre y cierra la presentación con las cifras reales (`AUC = 0,737`, `254/284`). |
| `plantilla_storytelling.md` (Apartados 1–4 y 6) | ✔ | Arco narrativo completo y pitch de 3 minutos bien medido. |
| `README.md` del Sprint 17 | ✔ | Incluye reparto de voces y lista de comprobación completa. |

**Puntuación (1–4) de quien revisa:**

| Criterio | Puntuación | Comentario breve |
|---|---|---|
| Corrección técnica | 4 | Respeta todas las cifras congeladas del Sprint 16 tras la revisión del 11/12. |
| Reproducibilidad | 4 | El reparto de turnos y tiempos permite ensayar y repetir la defensa con precisión. |
| Análisis y comunicación al cliente | 4 | Engancha desde el primer minuto con el problema real del tizón en finca. |
| IA responsable | 4 | Incorpora la precaución de revisión humana dentro del propio mensaje único. |

**Rúbrica del proyecto · criterio I, «Defensa»** (marca con ✔ el nivel de la defensa que has visto):

| Nivel | Qué se ve | Lo que he visto |
|---|---|---|
| Insuficiente | No presenta todo el equipo o no responde | |
| Suficiente | Discurso correcto, demo con fallos | |
| Bueno | Relato claro, demo estable, respuestas sólidas | |
| Excelente | Además relato memorable para público no técnico, gestiona el tiempo y responde con datos | ✔ |

- **Lo que está muy bien:** El gancho inicial y cómo conecta el problema del agricultor con la necesidad de saber cuándo no fiarse del modelo.
- **Lo que yo cambiaría, y por qué:** Mantener el ritmo ágil en las 3 primeras diapositivas para dejar tiempo de sobra a la demostración en vivo.