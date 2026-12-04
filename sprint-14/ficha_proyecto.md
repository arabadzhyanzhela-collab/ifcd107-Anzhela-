# Ficha de proyecto · Equipo 5 Green

**Equipo:** 5 Green · **Fecha:** 04/12/2026 · **Versión:** 3 (rehecha tras el EDA con la hoja separada del fondo; qué cambió, al final)

## 1. Equipo y roles iniciales
| Persona | Rol en el Sprint 14 | Rotación prevista (S15 / S16) |
|---|---|---|
| Miguel | Scrum Master | *(por confirmar por el equipo)* |
| Fran | Responsable técnico | *(por confirmar por el equipo)* |
| Andrii | Responsable de datos | *(por confirmar por el equipo)* |
| Cristina | Responsable de IA responsable | *(por confirmar por el equipo)* |
| Anzhela | Documentación y entrega | *(por confirmar por el equipo)* |

## 2. Brief elegido y pregunta de negocio
- **Brief:** 2 Cultivos (hojas de papa).
- **Pregunta de negocio en una frase:** ¿podemos distinguir en una foto una hoja de papa sana de una enferma, y avisar cuando la respuesta no es de fiar, para que el agricultor decida qué plantas revisar primero?

## 3. Cliente y decisión que se apoyará
- **Quién usará el resultado:** la persona que cultiva papas o el técnico que la asesora.
- **Decisión concreta que mejorará:** qué plantas revisar o tratar primero y qué fotos enseñar a un técnico. **Hoy, sin el modelo,** se recorre la parcela mirando hoja por hoja: lleva tiempo y depende de la luz y de la experiencia de quien mira.

## 4. Datos
| Fuente (enlace) | Licencia | Tamaño | Variables clave | Limitaciones previstas |
|---|---|---|---|---|
| [PlantVillage-Dataset](https://github.com/spMohanty/PlantVillage-Dataset), carpetas de papa (Mohanty, Hughes y Salathé, 2016) | CC BY-SA 3.0, leída en la fuente (`README_HF.md`) | 2.152 fotos de 536 hojas: 152 fotos sanas (36 hojas) y 2.000 enfermas (500 hojas) | Brillo, contraste y verdor **de la hoja**; objetivo `hoja_enferma` (0 sana, 1 enferma) | Fotos de laboratorio, sin variedades canarias, pocas sanas, solo dos enfermedades |

Detalle en `plan_datos_licencias.md`. Solo datos reales.

## 5. Métrica de éxito y baseline
- **Métrica de negocio:** de cada 100 hojas enfermas, cuántas detecta (plagas que no se escapan) y, de cada 100 sanas, cuántas reconoce (visitas que no se pierden).
- **Métrica técnica:** F1 macro, que trata igual a sanas y enfermas. La exactitud no sirve: decir siempre «enferma» acierta el 93 %. De apoyo: acierto en sanas, acierto en enfermas y AUC.
- **Umbral de éxito acordado:** F1 macro por encima de 0,80 en validación por hoja, al menos 15 puntos por encima del baseline y menos de un 10 % de errores en los casos que el modelo dé por fiables.
- **Baseline previsto:** decir siempre «enferma» (F1 macro 0,49 en validación) y una regla de una sola medida, «enferma si la hoja es poco verde» (0,73).
- **Partición de los datos:** por hoja (hay unas 4 fotos de cada hoja): 70 % entrenamiento, 15 % validación y 15 % test, semilla 42, guardada en `data/particion_hojas.csv`. El test no se mira hasta tener candidato.

## 6. Modelos previstos (≥ 3, incluyendo redes neuronales)
- **Enfoque elegido y por qué:** el dato es una foto, pero hay muy pocas hojas sanas (36) para entrenar una red de imágenes y hay que poder explicar la respuesta. Se resumen las fotos en tres medidas de color de la hoja y se comparan modelos de tabla.
1. Regresión logística  2. Árbol y bosque aleatorio  3. Boosting de árboles  4. Vecinos más cercanos  5. Red neuronal (`MLPClassifier`)

## 7. Demostrador previsto
- **Tecnología:** Streamlit o Gradio. **Qué hará:** se sube la foto de una hoja de papa sobre fondo liso, contesta «sana» o «enferma» con su probabilidad y muestra el aviso «no fiarse, revisar» cuando duda.
- **Plan B si falla la demo:** vídeo de 90 s.

## 8. Riesgos y mitigación
| Riesgo | Tipo | Mitigación |
|---|---|---|
| El fondo de la foto delata la clase en PlantVillage: un modelo puede acertar sin mirar la hoja | datos / modelo | Usar solo medidas de la hoja y vigilar con una prueba que solo ve el fondo |
| Fotos de laboratorio: en el campo canario puede fallar | datos / uso | Decirlo en la demo y probar con fotos propias en el Sprint 16 |
| Contesta «sana» o «enferma» aunque la foto no sea de papa | uso | Aviso fijo en la demo y prueba con otras plantas en el Sprint 16 |
| Muy pocas hojas sanas (36): las cifras sobre sanas son poco seguras | datos | Dar el acierto en sanas aparte y con su margen; conseguir más hojas sanas |

*Clasificación preliminar AI Act: riesgo mínimo (apoyo a una decisión agrícola, con revisión humana) · ¿Datos personales? no*

## 9. Backlog inicial y objetivo de cada sprint
- **Historias principales:** ficha y licencia, EDA, baseline, comparar modelos, evaluación y prueba con fotos propias, demostrador con aviso, memoria y defensa (14 historias en `backlog_y_sprints.md`).
- **Objetivo S14:** plan cerrado, licencia leída en la fuente y baseline por hoja. · **Objetivo S15:** candidato elegido con validación y probado una vez en test. · **Objetivo S16:** evaluación, fotos propias, demostrador y memoria. · **Objetivo S17:** defensa.

---
**Qué cambió respecto a la versión 1 y por qué**
- **Tras la revisión del docente:** la partición pasó de aleatoria por foto a **por hoja**, porque hay varias fotos de cada hoja.
- **Tras el EDA:** las medidas se toman **solo en la hoja**. En la foto entera el fondo ayudaba a adivinar la clase (hallazgo 2 de `01_eda.ipynb`).
- **Se recupera la métrica original (F1 macro y su umbral).** El 03/12 se había cambiado por «AUC mayor que 0,5» después de ver los resultados; una métrica no se cambia después de verlos.
- **Licencia corregida:** CC BY-SA 3.0, no «CC BY-SA 4.0» ni «dominio público».

**Firmas del equipo (nombres):** *(pendiente: el equipo revisa y firma esta versión)* · **Respuesta del docente:** ☐ GO ☐ GO con cambios ☐ NO-GO
