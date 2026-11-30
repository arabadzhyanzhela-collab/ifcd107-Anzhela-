# Equipo 5 Green · IFCD107 — Sprint 13 · Repaso práctico de modelos, evaluación y casos de negocio

Carpeta de entregas del **Sprint 13** del equipo **5 Green** (`IFCD107`), centrada en consolidar el flujo completo de Machine Learning y Deep Learning: selección en validación, mirada única a prueba (*test*), detección de fugas de datos (*data leakage*), comparación frente a rivales simples, ajuste de umbrales según costes reales y análisis de casos de negocio (TurisData y caso propio).

* **Equipo:** 5 Green (Cristina, Miguel, Fran, Andrii, Anzhela)

* **Fecha de cierre:** 25/11/2026

## Equipo y roles (Sprint 13)

* **Scrum Master:** Fran

* **Responsable técnico:** Cristina

* **Responsable de datos:** Miguel

* **Responsable de IA responsable:** Andrii

* **Documentación y entrega:** Anzhela

> **Rotación de roles:** Los roles rotan al cierre de cada sprint (`S14 -> S15 -> S16 -> S17`) para que todo el equipo participe en la coordinación, modelado, datos, IA responsable y documentación.

## Contenido de la carpeta `sprint-13/`

* **`informe_de_trabajo_ifcd107.md`** — Resumen ejecutivo con los resultados del reto exprés, los informes de caso para TurisData y las puntuaciones obtenidas en las prácticas.

* **`Copia de Reto_expres_plantilla.ipynb`** — Cuaderno de Google Colab con el desarrollo y evaluación única en test de la red neuronal densa sobre `tramposos_juego.csv` (`AUC = 0,982`, exactitud `97,4 %`).

* **`Asistente con documentos · IFCD107.pdf`** — Práctica de subastas cerradas y optimización de presupuesto/umbral (`49 / 50`, `98 %`).

* **`Caso propio · IFCD107.pdf`** — Planteamiento y análisis aplicado a nuestro caso propio de proyecto.

* **`El buscador que nunca falla · IFCD107.pdf`** — Práctica *Detective de pipelines*: detección de fugas de datos y métricas engañosas (`90 / 90`, `100 %`).

* **`Entrevista de trabajo · IFCD107.pdf`** — Evaluación conceptual de tarjetas técnicas (`54 / 54`, `100 %`).

* **`Reservas que se cancelan · IFCD107.pdf`** — Práctica *Duelos de modelo*: selección con validación, mirada única a prueba y rivales simples (`54 / 54`, `100 %`).

* **`Rival_Simple_prueba_ · IFCD107.pdf`** — Comparativa frente a modelos base (rivales simples exigentes).

* **`Ronda 3 · IFCD107.pdf`** — Actividad *Memorama de modelos* (`3 / 24`, `13 %`; marcada para repaso).

* **`Semanas raras · IFCD107.pdf`** — Análisis de anomalías y comportamiento fuera de lo habitual en series/datos.

* **`¿Avisamos a quien vaya a cancelar_ · IFCD107.pdf`** — Análisis de decisión por costes de falsos positivos y falsos negativos.

* **`README.md`** — Guía de la entrega y organización del equipo en el Sprint 13.

## Cómo reproducirlo en 4 pasos

1. Abrir `Copia de Reto_expres_plantilla.ipynb` en **Google Colab**.

2. Cargar el conjunto de datos `tramposos_juego.csv` (4.000 casos, 8 variables de entrada).

3. Ejecutar las celdas de arriba abajo respetando la semilla fija y la partición previa (entrenamiento, validación y prueba reservada).

4. Revisar `informe_de_trabajo_ifcd107.md` y los PDF adjuntos para consultar las decisiones de umbral, ahorro económico estimado y conclusiones de cada dinámica.

## Estado actual (Sprint 13)

* **Hecho:** Reto exprés de red neuronal completado (`97,4 %` de exactitud y `AUC 0,982` en test), informes de caso para TurisData (clasificador de reseñas negativas con ahorro de `7.500 €` y asistente web con umbral `0.2` con ahorro de `340 €`), caso propio y 5 dinámicas prácticas superadas entre el `98 %` y el `100 %`.

* **Pendiente para S14–S17:** Repetir *Memorama de modelos (Ronda 3)* para afianzar el mapa de algoritmos e iniciar el proyecto principal del equipo (*¿Hoja sana o enferma, y cuándo no fiarnos del modelo? Papas*) con EDA, baseline, experimentación y defensa final.

## Uso de IA

Se ha utilizado asistencia de IA para apoyar en la redacción de borradores, estructuración de los informes y revisión de código en Colab, comprobando manualmente todas las métricas, particiones, cálculos de ahorro y decisiones del equipo.