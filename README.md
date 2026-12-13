# ¿Hoja de papa sana o enferma, y cuándo no fiarnos del modelo? · Equipo 5 Green

> **Los Sprints 14 y 15 son una versión de referencia**, rehecha desde cero por el docente con ayuda de IA el 04/12/2026. Qué cambia y qué tiene que hacer el equipo: [`LEEME_REFERENCIA.md`](LEEME_REFERENCIA.md).

**Brief:** 2 Cultivos · **Curso:** IFCD107 · Especialista en IA · **Defensa:** día 2 del Sprint 17 (14/12/2026)

## 1. El problema en 3 líneas
- **Pregunta de negocio:** ¿podemos distinguir en una foto una hoja de papa sana de una enferma, y avisar cuando la respuesta no es de fiar?
- **Decisión que apoya y para quién:** qué plantas revisar o tratar primero; para quien cultiva papas o el técnico que le asesora.
- **Métrica de éxito:** negocio: hojas enfermas que no se escapan y hojas sanas que no se dan por enfermas · técnica: F1 macro · baseline: regla del verdor (0,742); umbral: por encima de 0,80 y 15 puntos sobre el baseline.

## 2. Resultados en una tabla
| Modelo | F1 macro (validación, 6 pliegues por hoja) | F1 macro en test | Tiempo | Notas |
|---|---|---|---|---|
| Baseline: siempre «enferma» | 0,481 ± 0,004 | — | < 1 s | No reconoce ninguna hoja sana |
| Baseline: regla del verdor de la hoja | 0,742 ± 0,028 | 0,714 | 2 s | Una medida y un corte |
| Regresión logística | 0,805 ± 0,055 | — | < 1 s | Reconoce 57 de cada 100 sanas |
| Red neuronal (MLP) | 0,901 ± 0,029 | — | 3 s | La mejor media; empata con el candidato |
| **Candidato: 15 vecinos más cercanos** | **0,888 ± 0,038** | **0,860** (de 0,49 a 0,98) | < 1 s | Detecta 99 de cada 100 enfermas y reconoce 75 de cada 100 sanas |

El test se miró una sola vez y solo tiene 4 hojas sanas: por eso el margen es tan ancho. Detalle en `sprint-15/justificacion_candidato.md` y `sprint-15/registro.csv`.

> **Nota S16:** el demostrador de `sprint-16/` usa otro modelo (medidas de la imagen completa, porque la app no recibe la hoja recortada). Sus cifras, más bajas, están en `sprint-16/README.md` y `sprint-16/model_card.md`.

## 3. Estructura del repositorio
```
.
├── README.md                  # este archivo
├── requirements.txt           # versiones fijas
├── data/                      # inventario y reparto por hoja (las fotos se descargan, no se suben)
├── sprint-14/                 # ficha, plan de datos, 01_eda, 02_baseline, backlog, riesgos, descargar_datos.py
├── sprint-15/                 # 03_modelos, registro.csv, justificación, modelo, metadatos, explicación
├── sprint-16/                 # evaluación, demostrador, model card y autoevaluaciones
├── sprint-17/                 # (defensa)
└── sprint-00/ … sprint-13/    # retos anteriores del curso
```
Cada `sprint-NN/` lleva además una hoja `autoevaluacion_nombre.md` por persona y, en los sprints 14 y 15, una carpeta `revision_docente/`. En `notebooks/` hay una prueba del equipo con una red de imágenes («Técnica de explicación»), que no forma parte de la entrega.

## 4. Cómo reproducirlo (pasos exactos)
**Requisitos:** Python 3.13 · Linux (probado) · sin GPU · `git` instalado.

```bash
git clone https://github.com/arabadzhyanzhela-collab/ifcd107-Anzhela-.git
cd ifcd107-Anzhela-
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python sprint-14/descargar_datos.py     # descarga las fotos de papa (unos 75 MB) y comprueba huella y licencia
jupyter nbconvert --to notebook --execute --inplace sprint-14/01_eda.ipynb
jupyter nbconvert --to notebook --execute --inplace sprint-14/02_baseline.ipynb
jupyter nbconvert --to notebook --execute --inplace sprint-15/03_modelos.ipynb
```
Tiempo total aproximado: 5 minutos. **Semilla fija:** `SEMILLA = 42` (primera celda de cada cuaderno).

**Qué debe salir:**
- `01_eda.ipynb`: inventario con huella `3ef955b5`, «¿Sale igual que el que ya estaba guardado? True».
- `02_baseline.ipynb`: en validación, F1 macro **0,486** para «siempre enferma» y **0,725** para la regla del verdor.
- `03_modelos.ipynb`: candidato `Vecinos_15`, F1 macro **0,888 ± 0,038** en validación y **0,860** en test.

**En Google Colab:** abrir el cuaderno desde GitHub y ejecutar antes esta celda, para que encuentre `data/`:
```python
!git clone https://github.com/arabadzhyanzhela-collab/ifcd107-Anzhela-.git
%cd ifcd107-Anzhela-/sprint-14      # o sprint-15 para 03_modelos
```
Colab trae otras versiones de las bibliotecas. El reparto por hoja es el mismo, porque se lee de `data/particion_hojas.csv`. Comprobado también con scikit-learn 1.9.1, numpy 2.5.5 y pandas 3.1.2: salen las mismas cifras.

## 5. Cómo lanzar el demostrador
```bash
pip install -r requirements.txt
pip install -r "sprint-16/Hoja sana o emferma/Sprint16/demostrador/requirements.txt"
cd "sprint-16/Hoja sana o emferma/Sprint16/demostrador"
python -m streamlit run app.py        # http://localhost:8501
```
Pruebas: `cd "sprint-16/Hoja sana o emferma/Sprint16" && python -m pytest -q` (6 pasan). Detalle, cifras y limitaciones en `sprint-16/README.md`. Vídeo plan B (34 s): [`sprint-17/Detección de Hojas Enfermas · Patata … .mp4`](sprint-17/Detecci%C3%B3n%20de%20Hojas%20Enfermas%20%C2%B7%20Patata%20-%20Google%20Chrome%202026-12-11%2012-57-42.mp4).

## 6. Datos y licencias
| Conjunto | Fuente | Licencia | ¿Incluido en el repo? |
|---|---|---|---|
| PlantVillage-Dataset, carpetas de papa | https://github.com/spMohanty/PlantVillage-Dataset (versión `7f7ecc7`) | CC BY-SA 3.0 | Las fotos no (se descargan con el script). Las tablas de `data/` sí, con la misma licencia |

**No hay datos personales** en el repositorio: son fotos de hojas, sin personas, lugar ni fecha.

## 7. IA responsable (resumen)
- Clasificación de riesgo (AI Act): **mínimo**. Datos personales: **no**.
- Principales riesgos y medidas: el fondo de las fotos delata la clase (solo se usan medidas de la hoja), las fotos son de laboratorio (prueba con fotos propias en el Sprint 16) y hay muy pocas hojas sanas (se da su acierto aparte y con margen). Detalle en `sprint-14/riesgos_eticos.md`.
- **Limitaciones y usos no permitidos:** solo hojas de papa sueltas sobre fondo liso; no distingue otras plantas ni otras enfermedades; la respuesta es orientativa y no sustituye a mirar la planta.
- **Uso de IA:** en esta versión de referencia el código de los cuadernos y la redacción de los documentos se generaron con un asistente de IA por encargo del docente. **Se comprobó:** la licencia en la fuente (CC BY-SA 3.0, no 4.0), y que los cuadernos repiten las cifras desde un clon limpio. **Se cambió** lo que la IA hizo mal: una red con parada temprana que no aprendía, y la idea de que con la semilla bastaba para repetir el reparto. Detalle en `sprint-15/justificacion_candidato.md` (apartado 8). El equipo debe sustituir este párrafo por lo que haga y compruebe por su cuenta.

## 8. Equipo y contribuciones
| Persona | Usuario de GitHub | Rol (S14) | Roles S15 / S16 | Contribución principal |
|---|---|---|---|---|
| Miguel | mafg2681 | Scrum Master | *(por confirmar)* | *(por rellenar)* |
| Fran | JFC2025 | Responsable técnico | *(por confirmar)* | *(por rellenar)* |
| Andrii | andriicepia-crypto | Responsable de datos | *(por confirmar)* | *(por rellenar)* |
| Cristina | cristinamercury | Responsable de IA responsable | *(por confirmar)* | *(por rellenar)* |
| Anzhela | arabadzhyanzhela-collab | Documentación y entrega | *(por confirmar)* | *(por rellenar)* |

Los roles del Sprint 14 son los de la ficha. La ficha, el backlog y los riesgos daban versiones distintas: el equipo tiene que fijar una sola. **Todas las personas** deben tener commits propios.

## 9. Evidencias de metodología
- Backlog y retrospectivas: `sprint-14/backlog_y_sprints.md`. Tablero: *(enlace o capturas, por añadir)*.

## 10. Créditos y licencia del código
Datos: Mohanty, Hughes y Salathé (2016), *PlantVillage-Dataset*, CC BY-SA 3.0. Librerías: numpy 2.4.6, pandas 2.2.3, scikit-learn 1.6.1, joblib 1.6.0, pillow 13.0.0, matplotlib 3.11.2. Licencia del código: *(por decidir por el equipo)*.

## Revisión con la rúbrica
**Revisado por:** *(pendiente: una persona del equipo que no haya escrito esa parte)* · **Fecha:** *(pendiente)*

| Criterio | Nivel (1–4) | Prueba: una frase de lo que has comprobado |
|---|---|---|
| Corrección técnica | *(pendiente)* | |
| Reproducibilidad | *(pendiente)* | |
| Análisis y comunicación al cliente | *(pendiente)* | |
| IA responsable | *(pendiente)* | |

**Lo primero que mejoraríamos:** *(pendiente)*

## Reglas del equipo
- Todos hacemos *commits*: tiene que aparecer cada integrante en el historial.
- Cada fichero tiene una persona responsable; se edita, no se borra y se vuelve a subir.
- **Nunca** subimos claves, contraseñas ni datos personales.
