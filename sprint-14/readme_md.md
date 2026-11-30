# Equipo 5 Green · IFCD107 — ¿Hoja sana o enferma, y cuándo no fiarnos del modelo? (Papas)

Proyecto de monitoreo de la salud de cultivos (**hojas de papa**) basado en el conjunto público *PlantVillage-Dataset* (`https://github.com/spMohanty/PlantVillage-Dataset.git`), con enfoque en la detección de hoja sana vs. enferma y en activar una **regla de fiabilidad («cuándo no fiarnos del modelo»)** ante baja confianza o limitaciones de dominio (como su aplicación en papas canarias).

* **Equipo:** 5 Green (Cristina, Miguel, Fran, Andri, Anzhela)

* **Carpeta del Sprint 14:** https://github.com/cCoolBoox/IFCD107-alumnado/tree/main/sprints/S14

## Equipo y roles (Sprint 14)

* **Scrum Master:** Miguel

* **Responsable técnico:** Fran

* **Responsable de datos:** Andri

* **Responsable de IA responsable:** Anzhela

* **Documentación y entrega:** Cristina

> **Rotación de roles:** Los roles rotan al cierre de cada sprint (`S14 -> S15 -> S16 -> S17`) para que todo el equipo participe en la gestión, datos, modelado, IA responsable y entrega.

## Entregables principales y autoría (Sprint 14)

1. **Plan de datos y licencias · Equipo 5 Green** *(Corregido según dictamen S14)* — Responsable de datos: **Andri**

2. **`sprint-14/01_eda.ipynb` · 01 · EDA** (*«¿Hoja sana o enferma, y cuándo no fiarnos del modelo? Papas»*) — Autor: **Miguel**

3. **`sprint-14/02_baseline.ipynb` · 02 · Baseline y Regla de Fiabilidad** (*«¿Hoja sana o enferma, y cuándo no fiarnos del modelo? Papas»*) — Autor: **Fran**

4. **Revisión de riesgos, RGPD / AI Act y uso de IA** — Responsable de IA responsable: **Anzhela**

5. **Documentación, README y cierre de entrega** — Documentación y entrega: **Cristina**

## Cómo reproducirlo en 5 pasos (Google Colab / Local)

1. Clonar el repositorio del equipo y situarse en la raíz del proyecto (o abrir los cuadernos directamente en Google Colab).

2. Instalar dependencias si se ejecuta en local: `pip install -r requirements.txt`.

3. Descargar las carpetas de papa de *PlantVillage-Dataset* en `data/PlantVillage-Dataset` (o ejecutar la celda inicial de descarga en `sprint-14/01_eda.ipynb`; si no está clonado, el cuaderno cuenta con respaldo reproducible con `SEMILLA = 42`).

4. Ejecutar `sprint-14/01_eda.ipynb` de arriba abajo (`SEMILLA = 42`) para generar el inventario normalizado, verificar el escalado `[0, 1]`, revisar calidad y comprobar ausencia de fugas.

5. Ejecutar `sprint-14/02_baseline.ipynb` de arriba abajo (`SEMILLA = 42`) con partición agrupada por hoja (`GroupShuffleSplit`), métrica `F1_macro` y la regla de fiabilidad («cuándo no fiarse»).

## Estado actual (Sprint 14)

* **Hecho:** descarga selectiva de las 2.152 imágenes de papa (1.000 *Early_blight*, 1.000 *Late_blight*, 152 *healthy*; 92,9 % enfermas, 536 hojas), EDA con escala `[0, 1]`, baseline con partición por hoja sin fuga de datos, regla de fiabilidad, plan de datos/licencias corregido según dictamen S14 (`CC BY-SA 4.0`), análisis RGPD/AI Act y autoevaluaciones/coevaluaciones individuales en `sprint-14/`.

* **Pendiente para S15–S17:** entrenamiento, registro y comparación de modelos (S15), evaluación única en test, prueba fuera de PlantVillage, demostrador y memoria técnica (S16), y defensa final (S17).

## Uso de IA en este sprint

* **Qué pedimos a la IA:** borradores de estructura documental, celdas de exploración/baseline con `SEMILLA = 42` y ejemplos de reglas de confianza para hojas de papa.

* **Qué comprobamos a mano:** revisamos todo el código línea a línea, verificamos las salidas y métricas, comprobamos que no hubiera fuga de datos en la partición y validamos que la licencia (`CC BY-SA 4.0`) y los límites respecto a las papas canarias quedaran bien documentados.

* **Qué cambiamos:** adaptamos los textos a un lenguaje claro de estudiantes, ajustamos el enfoque al monitoreo de la salud de las papas canarias y aplicamos las correcciones del dictamen de S14.

## Revisión con la rúbrica (Sprint 14)

* **Corrección técnica (Nivel 3–4):** `01_eda.ipynb` y `02_baseline.ipynb` se ejecutan de arriba abajo con `SEMILLA = 42`, métrica (`F1_macro`) y partición agrupada por hoja definidas antes de evaluar, informe de calidad y regla de cuándo no fiarse.

* **Reproducibilidad (Nivel 3–4):** referencia a `PlantVillage-Dataset`, respaldo reproducible si no está clonado en Colab, `requirements.txt` y `README.md` actualizado.

* **Análisis y comunicación al cliente (Nivel 3–4):** pregunta clara en una frase, cliente, decisión y explicación sencilla de cuándo pedir revisión humana si el modelo duda.

* **IA responsable (Nivel 3–4):** uso de IA declarado y revisado a mano, clasificación RGPD / AI Act y riesgos específicos vinculados a papas canarias.