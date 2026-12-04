# Sprint 15 · Reto «El mejor modelo, demostrado» · Equipo 5 Green

> **Versión de referencia (04/12/2026), preparada por el docente con ayuda de IA.** Sustituye a la entrega anterior, que elegía el modelo con otra métrica, medía la foto entera y había hecho ajustes mirando el test. Lo que el equipo tiene que hacer con ella está al final.

Proyecto: **¿hoja de papa sana o enferma, y cuándo no fiarnos del modelo?** (Brief 2, PlantVillage, CC BY-SA 3.0). Parte de la ficha, el plan de datos y el *baseline* del [Sprint 14](../sprint-14/).

## Qué se entrega
- [`03_modelos.ipynb`](03_modelos.ipynb): el cuaderno, ejecutado de arriba abajo, con el registro, el reparto, los modelos, la comprobación de fugas, la elección, el test (una vez), el guardado y la explicación.
- [`registro.csv`](registro.csv): una fila por prueba (28 filas, con el *baseline* en la primera).
- [`justificacion_candidato.md`](justificacion_candidato.md): tabla comparativa, candidato razonado, test, explicación, uso de IA y «Revisión con la rúbrica».
- [`modelo_candidato.joblib`](modelo_candidato.joblib) y [`metadatos.json`](metadatos.json): el modelo y sus datos. Los genera el cuaderno.
- [`explicacion_modelo.png`](explicacion_modelo.png): importancia de las medidas por permutación. La genera el cuaderno.
- `autoevaluacion_*.md`: las hojas personales. **Son las de la entrega anterior** y hablan del modelo antiguo: cada persona tiene que rehacer la suya.
- `revision_docente/`: las revisiones del docente de la entrega anterior.

## Resultado en tres líneas
- **Candidato:** 15 vecinos más cercanos, con tres medidas de color tomadas solo en la hoja.
- **Validación (6 pliegues por hoja):** F1 macro 0,888 ± 0,038, frente a 0,742 de la regla del verdor. Detecta 99 de cada 100 hojas enfermas y reconoce 75 de cada 100 sanas.
- **Test (una vez):** F1 macro 0,860, con un margen muy ancho (de 0,49 a 0,98) porque solo hay 4 hojas sanas.

## Cómo se repite
1. Seguir el apartado «Cómo reproducirlo» del [README de la raíz](../README.md) hasta ejecutar los dos cuadernos del Sprint 14.
2. Ejecutar `03_modelos.ipynb` de arriba abajo (*Reiniciar y ejecutar todo*; 1 o 2 minutos). El registro se rehace entero.
3. Deben salir las mismas cifras: `Vecinos_15` con **0,888 ± 0,038** en validación y **0,860** en test. Los tiempos de la columna `tiempo_s` cambian de un ordenador a otro.

Versiones: Python 3.13.18, numpy 2.4.6, pandas 2.2.3, scikit-learn 1.6.1, joblib 1.6.0. Semilla: `SEMILLA = 42`. Huella de los datos: `3ef955b5`. Huella del reparto: `3136f8fa`.

## Qué tiene que hacer el equipo
1. **Repetir y firmar.** En la celda del registro, cada persona pone su nombre en el bloque que ejecuta (`RESPONSABLE`) y `FECHA_FIJA = None`. El reto pide al menos una fila de cada persona.
2. **Entenderlo.** Quien firma un bloque tiene que saber explicar cada línea. Si algo no se entiende, se pregunta antes de firmar.
3. **Revisar con la rúbrica.** Una persona que no haya escrito la justificación rellena la tabla del final de `justificacion_candidato.md`.
4. **Rehacer las autoevaluaciones** y la retrospectiva del Sprint 15 (`sprint-14/backlog_y_sprints.md`).
5. **No volver a elegir modelo mirando el test.** El test ya se ha mirado una vez.
