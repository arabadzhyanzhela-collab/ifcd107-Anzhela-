# Autoevaluación y coevaluación · Sprint 16 · Andri (Andrii)

- **Equipo:** 5 Green · **Miembro:** Andri (Andrii) · **Proyecto:** Salud de cultivos («Detección de Hojas Enfermas en Cultivos de Patata»)

## 1. Autoevaluación
| Criterio | Nivel (1–4) | Evidencia concreta y qué falta para el 4 |
|---|---|---|
| Corrección técnica | 3 | Coordiné la integración entre el cuaderno de evaluación (`04_evaluacion_final_patatas.ipynb`) y el demostrador (`S16_01_demostrador_patatas.ipynb`), faltando ampliar las pruebas de coherencia a más combinaciones de brillo/verdor. |
| Reproducibilidad | 4 | Verifiqué la huella MD5 de los datos, la continuidad con el modelo candidato del Sprint 15 (`RandomForest_prof6`) y la ejecución ordenada de ambos cuadernos con `SEMILLA = 42`. |
| Análisis y comunicación al cliente | 4 | Ejercí el rol de Scrum Master del Sprint 16 asegurando que los entregables respondan directamente a la decisión del agricultor (qué hojas revisar y cuándo no fiarse). |
| IA responsable | 3 | Supervisé que las limitaciones de `PlantVillage-Dataset` y la ausencia de datos personales quedaran documentadas en `metadatos.json` y en el `README.md`, quedando pendiente revisar el vídeo plan B. |

- **Qué he hecho:** coordinación del Sprint 16 como Scrum Master, verificación del flujo de datos y modelos entre S15 y S16, y comprobación de las pruebas de sentido común.
- **Qué me ha costado y cómo lo resolví:** coordinar que los nombres de archivos (`modelo_patatas.joblib` y `metadatos.json`) coincidieran exactamente entre el cuaderno de evaluación y el del demostrador; lo resolví unificando las rutas en `demostrador/modelo/`.
- **Qué haré distinto en el próximo sprint:** cerrar todas las subidas y commits individuales con mayor antelación para revisar el repositorio completo con calma.

## 2. Coevaluación
- **Trabajo revisado:** entrega del Sprint 16 del equipo 5 Green · **Revisado por:** Andri (Andrii)
- **Evidencia revisada:** estructura completa de `sprint-16/` (✔), cuadernos ejecutados (✔) y autoevaluaciones del equipo (✔).
- **Lo que está muy bien:** la disciplina del equipo al aplicar `StratifiedGroupKFold` por hoja para evitar fugas entre fotos de la misma hoja durante las mitigaciones.
- **Qué cambiaría:** verificar que los 5 miembros realicen su commit desde su propia cuenta de GitHub al subir cada archivo.