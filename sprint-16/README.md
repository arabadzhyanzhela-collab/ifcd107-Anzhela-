# Sprint 16 · Evaluación final, mitigación y demostrador · Equipo 5 Green

**Proyecto:** ¿Hoja de papa sana o enferma, y cuándo no fiarnos del modelo? (Brief 2, Cultivos) · **Datos:** PlantVillage-Dataset, carpetas de papa (CC BY-SA 3.0) · **Semilla:** 42

Este sprint añade un demostrador (app web y API) que dice si la foto de una hoja de papa parece sana o enferma, y avisa con «NO FIABLE» cuando conviene que lo mire una persona. Los Sprints 14 y 15 son la versión de referencia (ver `LEEME_REFERENCIA.md`); el modelo de este sprint es **otro**: usa medidas de la imagen completa porque una foto cualquiera no trae la hoja recortada.

## Qué hay en esta entrega

| Carpeta o fichero | Qué es |
|---|---|
| `Hoja sana o emferma/Sprint16/04_evaluacion_final_patatas.ipynb` | Evalúa el modelo en el test con intervalo, analiza errores por iluminación, prueba 3 mitigaciones y guarda `modelo_patatas.joblib` y `metadatos.json` |
| `Hoja sana o emferma/Sprint16/S16_01_demostrador_patatas.ipynb` | Plantilla del demostrador (genera `logica.py`, `app.py` y `api.py`). **No ejecutar A4, A9 y A11 sobre esta carpeta:** reescriben ficheros ya revisados |
| `Hoja sana o emferma/Sprint16/demostrador/` | App Streamlit (`app.py`), API FastAPI (`api.py`), lógica (`logica.py`), modelo y metadatos |
| `Hoja sana o emferma/Sprint16/tests/` | 6 pruebas `pytest` |
| `Hoja sana o emferma/datos/` | Inventario de fotos y reparto por hoja (`particion_hojas.csv`) |
| `Hoja sana o emferma/Sprint16/docs/` | Figuras |
| `../sprint-17/Detección de Hojas Enfermas · Patata … .mp4` | Vídeo de respaldo (plan B), 34 s |
| `autoevaluacion_*.md` | Una por persona |

## Cómo lanzar el demostrador

Requisitos: Python **3.13** (probado con 3.13.18), `git`, Linux o Windows, sin GPU.

```bash
git clone https://github.com/arabadzhyanzhela-collab/ifcd107-Anzhela-.git
cd ifcd107-Anzhela-
python3.13 -m venv .venv
source .venv/bin/activate                 # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install -r "sprint-16/Hoja sana o emferma/Sprint16/demostrador/requirements.txt"
cd "sprint-16/Hoja sana o emferma/Sprint16/demostrador"
python -m streamlit run app.py            # abre http://localhost:8501
```

Pruebas automáticas (desde `Sprint16/`, no desde `demostrador/`):

```bash
cd "sprint-16/Hoja sana o emferma/Sprint16"
python -m pytest -q                       # 6 pasan
```

API (opcional): `cd demostrador && python -m uvicorn api:app` y abre `http://127.0.0.1:8000/docs`.
**Plan B:** vídeo de respaldo de 34 s (caso de demostración grabado en local): [Detección de Hojas Enfermas · Patata](../sprint-17/Detecci%C3%B3n%20de%20Hojas%20Enfermas%20%C2%B7%20Patata%20-%20Google%20Chrome%202026-12-11%2012-57-42.mp4)

## Resultados (test por hoja: 300 fotos de 75 hojas, solo 16 fotos sanas = 4 hojas)

| | Valor |
|---|---|
| AUC en test | 0,737 |
| F1 macro en test, con el umbral 0,31 elegido en validación cruzada por hoja | 0,561 |
| Con el corte por defecto (0,50), sin mitigar | F1 macro 0,486 |
| Acierto con el umbral 0,31 | 254 de 284 fotos enfermas · 5 de 16 sanas |
| Validación cruzada por hoja (F1 macro) | sin mitigar 0,481 · pesos balanceados 0,605 · + umbral 0,639 · + filtro de fiabilidad 0,652 |

**Con solo 4 hojas sanas en el test el margen es muy ancho** (IC 95 % del AUC del modelo sin mitigar: 0,646–0,869). Estas cifras son más bajas que las de S15 (`Vecinos_15`, F1 0,860) porque S15 mide solo la hoja recortada y aquí se mide la imagen completa, que es lo único que recibe la app.

## Cuándo no fiarse (lo que hace la app)

Marca **NO FIABLE** si el contraste es menor de 15, el brillo está fuera de 45–215 o la probabilidad está entre 35 % y 65 %. El diagnóstico «ENFERMA» se da desde el 31 % (el umbral elegido en validación cruzada), que favorece no dejar escapar hojas enfermas a costa de dar falsas alarmas en las sanas.

## Limitaciones

- Solo hojas de papa sueltas, fotografiadas como en PlantVillage (fondo liso). Con otra planta o un objeto contesta igualmente (en la prueba fuera de dominio, tomatera, vid, platanera y mano dieron entre 0,71 y 0,99 de «enferma»).
- Las medidas son de toda la imagen, fondo incluido; el fondo puede delatar la clase (lo que S14 corrigió midiendo solo la hoja).
- Pocas hojas sanas (152 fotos en total) y fotos de laboratorio, no de campo.
- Es una ayuda orientativa; no sustituye mirar la planta.

## Qué se corrigió tras la revisión del 11/12/2026

La primera versión del demostrador daba la misma respuesta a toda hoja (0,766) porque el modelo se entrenó con las medidas en escala 0–1 y la app las enviaba en escala 0–255; además el test se había repartido por foto y no por hoja, de modo que las 431 fotos de test tenían su hoja en el entrenamiento (AUC 0,837 y F1 0,602, inflados). Se corrigieron las dos cosas, se hizo que la app muestre «NO FIABLE» y se añadieron pruebas que fallan si el modelo vuelve a dar lo mismo a una hoja sana y a una enferma.

## Revisión con la rúbrica


**Revisado por:** Cristina · **Fecha:** 11/12/2026


| Criterio | Nivel (1–4) | Prueba: una frase de lo que has comprobado |
|---|---|---|
| Corrección técnica | 3 | Clonado desde cero, pasan las `6` pruebas `pytest` y la app distingue sana/enferma con las métricas corregidas (`AUC = 0,737`, `F1_macro = 0,561`), aunque el test solo tiene `4` hojas sanas. |
| Reproducibilidad | 3 | Seguí paso a paso el README de S16 en una carpeta nueva con Python 3.13 y la aplicación arrancó en `http://localhost:8501` sin errores. |
| Análisis y comunicación al cliente | 3 | El README explica con claridad las limitaciones de medir la foto entera y por qué el umbral `0,31` prioriza detectar hojas enfermas. |
| IA responsable | 3 | Probé contraste `5` en la app y comprobé que muestra el aviso `NO FIABLE` para derivar a revisión humana, además de declarar los fallos fuera de dominio. |


**Lo primero que mejoraríamos:** Ampliar el conjunto de evaluación con más hojas sanas reales y añadir segmentación automática para separar la hoja del fondo antes de predecir.



 8. Equipo y contribuciones


| Integrante | Rol en el proyecto | Contribución principal en el Sprint 16 |
|---|---|---|
| **Anzhela** | Coordinación de entrega y documentación | Integración de enlaces de demostración, tabla de roles del equipo y revisión de documentación del demostrador. |
| **Cristina** | Calidad, pruebas en limpio y riesgos | Prueba de instalación desde cero del README, validación de casos límite (`NO FIABLE`) y revisión con la rúbrica. |
| **Miguel** | Auditoría de métricas y coherencia | Verificación de cifras entre `metadatos.json`, `sprint-16/README.md`, `model_card.md` y endpoint `/salud`. |
| **Fran** | Demostración funcional y comunicación | Pruebas de interfaz en Streamlit (`st.warning` ante bajo contraste) y grabación del vídeo Plan B de 90 s. |
| **Andrii** | Entorno técnico, datos y reproducción | Configuración de Python 3.13, descarga/verificación de datos y grabación del vídeo Plan B de 90 s. |



