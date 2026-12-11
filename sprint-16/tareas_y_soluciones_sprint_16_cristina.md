# Guía de Tareas y Soluciones · Sprint 16 · Cristina

**Equipo:** 5 Green  
**Tu rol en este cierre:** Prueba en limpio del README de S16 desde una carpeta nueva, relleno de la sección **«Revisión con la rúbrica»** en `README.md` raíz (13:00–13:30) y corrección de tu autoevaluación antes de las **13:45**.

---

## Tarea 1 · Prueba en limpio desde una carpeta nueva y vacía (13:00–13:30)

1. Crea una carpeta **totalmente nueva y vacía** (fuera de tu clon anterior) y sigue al pie de la letra los comandos de `sprint-16/README.md`:

```bash
mkdir prueba_limpia_s16
cd prueba_limpia_s16
git clone https://github.com/arabadzhyanzhela-collab/ifcd107-Anzhela-.git
cd ifcd107-Anzhela-
python3.13 -m venv .venv
source .venv/bin/activate                 # En Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install -r "sprint-16/Hoja sana o emferma/Sprint16/demostrador/requirements.txt"

# Ejecutar tests (deben pasar 6):
cd "sprint-16/Hoja sana o emferma/Sprint16"
python -m pytest -q

# Arrancar Streamlit:
cd demostrador
python -m streamlit run app.py
```

2. Comprueba en `http://localhost:8501`:
   * Foto sana → devuelve **«SANA»**.
   * Foto enferma → devuelve **«ENFERMA»**.
   * Contraste `5` → devuelve **«NO FIABLE»**.
   *(Si algo falla en esta prueba, avisa inmediatamente al docente antes de las 13:30).*

---

## Tarea 2 · Solución para `README.md` (raíz) · Sección «Revisión con la rúbrica»

Abre `README.md` en la raíz del repositorio y rellena la sección **«Revisión con la rúbrica»** con este texto honesto (sin poner 4 en Corrección técnica porque solo hay `4` hojas sanas en test):

```markdown
## Revisión con la rúbrica

**Revisado por:** Cristina · **Fecha:** 11/12/2026

| Criterio | Nivel (1–4) | Prueba: una frase de lo que has comprobado |
|---|---|---|
| Corrección técnica | 3 | Clonado desde cero, pasan las `6` pruebas `pytest` y la app distingue sana/enferma con las métricas corregidas (`AUC = 0,737`, `F1_macro = 0,561`), aunque el test solo tiene `4` hojas sanas. |
| Reproducibilidad | 3 | Seguí paso a paso el README de S16 en una carpeta nueva con Python 3.13 y la aplicación arrancó en `http://localhost:8501` sin errores. |
| Análisis y comunicación al cliente | 3 | El README explica con claridad las limitaciones de medir la foto entera y por qué el umbral `0,31` prioriza detectar hojas enfermas. |
| IA responsable | 3 | Probé contraste `5` en la app y comprobé que muestra el aviso `NO FIABLE` para derivar a revisión humana, además de declarar los fallos fuera de dominio. |

**Lo primero que mejoraríamos:** Ampliar el conjunto de evaluación con más hojas sanas reales y añadir segmentación automática para separar la hoja del fondo antes de predecir.
```

---

## Tarea 3 · Solución de `sprint-16/autoevaluacion_cristina.md` (sin Anexo B)

Copia este contenido exacto en `sprint-16/autoevaluacion_cristina.md` (aclarando que `validar_coherencia` y `mensaje_errores` están en el cuaderno `S16_01`; recuerda enviar el Anexo B al docente aparte y **no** subirlo al repositorio):

```markdown
# Autoevaluación · Sprint 16 · Evaluación final, mitigación y demostrador

**Nombre:** Cristina  
**Equipo:** 5 Green  
**Fecha:** 11/12/2026  

## 1. Repaso rápido (Definition of Done)

| Pregunta | Mi respuesta |
|---|---|
| ¿Notebook `04_evaluacion_final_patatas.ipynb` ejecutado sobre el test agrupado por hoja (`300` fotos de `75` hojas)? | Sí |
| ¿Métricas finales documentadas con honestidad (`AUC = 0,737`, `F1_macro = 0,561` con umbral `0,31`)? | Sí |
| ¿Demostrador en Streamlit y API funcionando en local y pasando las `6` pruebas de `pytest`? | Sí |
| ¿Regla de abstención `NO FIABLE` activa en la app (`contraste < 15`, brillo fuera de `45–215` o probabilidad entre `35 %` y `65 %`)? | Sí |
| ¿Prueba en limpio del README realizada en carpeta nueva y revisión con la rúbrica anotada? | Sí |

## 2. Puntuación por criterio (1–4)

| Criterio | Puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | 3 | Se corrigió la escala `0–1` y la partición por hoja (`AUC = 0,737`, `F1_macro = 0,561`), aunque el test solo cuenta con `4` hojas sanas (`16` fotos). | Ampliar el conjunto de evaluación con más hojas sanas independientes en condiciones reales. |
| Reproducibilidad | 3 | Cloné el repositorio en una carpeta nueva siguiendo el README de S16, pasaron las `6` pruebas `pytest` y la app abrió en local. | Automatizar la descarga de datos y pruebas en un único script de verificación. |
| Análisis y comunicación al cliente | 3 | Documenté en el README y en la revisión de la rúbrica las limitaciones de medir la imagen completa y el comportamiento fuera de dominio. | Añadir ejemplos visuales en la documentación de cómo afecta el fondo a la predicción. |
| IA responsable | 3 | Verifiqué que `validar_coherencia` y `mensaje_errores` están documentados en el cuaderno `S16_01` y que la app avisa con `NO FIABLE` en casos dudosos o de baja calidad. | Incorporar un detector previo que rechace imágenes que no contengan una hoja de patata. |

## 3. Reflexión breve

- **Lo que más me costó fue** comprobar desde cero la instalación en carpeta limpia y revisar que no quedaran cifras antiguas de antes de corregir la fuga por foto (`0,837` / `0,602`), **porque** el margen con solo `4` hojas sanas en test es muy estrecho y exige mucha honestidad al evaluar.
- **He usado IA para** redactar la revisión con la rúbrica y comprobar la claridad de los pasos del README, **y lo que he comprobado a mano es** la ejecución de `pytest -q` (`6 passed`) y las pruebas en `app.py` con hoja sana, hoja enferma y contraste `5` (`NO FIABLE`).
```

---

## Paso Final · Subir tus cambios antes de las 13:45

```bash
git add README.md sprint-16/autoevaluacion_cristina.md
git commit -m "Revision rubrica en README y autoevaluacion S16 (Cristina)"
git pull --rebase origin main
git push
```