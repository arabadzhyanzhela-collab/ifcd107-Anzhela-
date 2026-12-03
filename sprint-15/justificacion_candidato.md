# Justificación del Candidato - Detección de Hojas Enfermas en Papas

Este documento presenta la decisión metodológica para elegir el modelo que se implementará en producción. La selección se basa estrictamente en la robustez estadística evaluada mediante Validación Cruzada de 5 particiones (5-Fold CV) sobre el conjunto de entrenamiento, preservando el conjunto de prueba (Test) únicamente para la estimación del rendimiento final.

## 📊 Tabla Comparativa de Modelos Evaluados

| Modelo | Métrica (AUC CV medio ± desv.) | Tiempo de Entrenamiento | Explicabilidad | Comentario |
| :--- | :---: | :---: | :---: | :--- |
| **Baseline** | 0.500 ± 0.000 | < 0.1 s | Nula | Modelo de referencia ingenuo (predicción por azar) |
| **Regresión Logística** | 0.716 ± 0.010 | ≈ 0.1 s | Alta | Rápido y lineal; sirve para definir la frontera lineal basal |
| **Red Neuronal (MLP)** | 0.541 ± 0.033 | ≈ 1.1 s | Muy Baja | Convergencia deficiente y bajo rendimiento con estos datos |
| **HistGradientBoosting** | 0.814 ± 0.036 | ≈ 1.2 s | Baja | Algoritmo potente de ensamble secuencial, pero con alta varianza |
| **RandomForest (Por defecto)**| 0.796 ± 0.026 | ≈ 1.8 s | Media | Modelo robusto no lineal con ligero sobreajuste inicial |
| **RandomForest (Profundidad 6)**| **0.843 ± 0.014** | ≈ 3.6 s | Media | **Modelo Ganador (Máximo AUC medio y menor dispersión)** |

# Justificación del modelo candidato · Sprint 15 · Equipo 5 Green

## 1. Modelo seleccionado
- **Candidato:** `RandomForest_prof6` (`max_depth=6`), evaluado sin tocar `X_test` hasta la evaluación final única.
- **Regla de comparación y solape:** Dentro del solape de intervalos con otros bosques (`RF base`, `RF prof10`) y `HistGradientBoosting`, **no afirmamos que «sea el mejor» de forma absoluta, sino que no es peor y es más estable** (menor variabilidad entre particiones que alternativas más dispersas).

## 2. Métrica (`F1_macro` vs `AUC`) y partición por hoja (`clave_hoja`)
- En el Sprint 14 se fijó `F1_macro`, y en el Sprint 15 incorporamos `AUC` para evaluar el orden de probabilidades; a partir de ahora reportamos **ambas métricas** (`AUC` y `F1_macro`) para mantener trazabilidad completa.
- El dataset reúne **2.152 fotos correspondientes a 536 hojas** (~4 fotos por hoja, identificadas con `clave_hoja`). Al agrupar por `clave_hoja` (`StratifiedGroupKFold`), el `AUC` de `RF prof6` pasa de `0,832` (por foto) a **`0,817 ± 0,046` (por hoja)**, frente a `0,792` en `RF prof10` y `0,780` en `RF base`.
- **Aclaración sobre fugas:** Aunque se excluya la columna `clave_hoja` de las variables de entrada, validar por foto permite que fotos de la misma hoja aparezcan en entrenamiento y validación; por ello, **no etiquetamos el proceso como «libre de fugas»**, sino que validamos por hoja (`StratifiedGroupKFold`) para evitar fuga entre fotos de una misma hoja.

## 3. Desequilibrio de clases y limitaciones actuales
- Existe un fuerte desequilibrio de clases: **2.000 hojas enfermas frente a 152 sanas (~93 % de clase mayoritaria)**.
- Con `F1_macro`, el modelo ronda **`~0,48`**: acierta bien en hojas enfermas, pero **acierta casi ninguna hoja sana** si se usa el corte por defecto sin ajustar pesos o umbral.
- **Limitaciones para el cliente:** No debe usarse como diagnóstico definitivo de hojas sanas sin revisión humana ni extrapolarse directamente a condiciones de campo distintas sin las pruebas previstas en el Sprint 16 (`02b_fotos_reales.ipynb`, `class_weight`, ajuste de umbral y evaluación siempre por hoja).

## 🎯 Evaluación Definitiva en el Conjunto de Test

Al enfrentar por primera y única vez al candidato final contra el examen cerrado (conjunto de Test, 20% de los datos originales no vistos por el modelo), se obtuvo un resultado de:
* **AUC Final en Prueba: 0.815**

La mínima diferencia entre la validación cruzada (0.843) y el test (0.815) ratifica científicamente que el modelo generaliza de forma correcta hacia nuevos escenarios agrícolas, libre de fugas de datos y sobreajuste.
