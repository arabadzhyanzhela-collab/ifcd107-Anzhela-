# Proyecto Final · Equipo 5 Green

- **Equipo:** 5 Green (Cristina, Miguel, Fran, Andri, Anzhela)
- **Brief elegido:** Salud de cultivos — *«Detección de Hojas Enfermas en Cultivos de Papas»*
- **Base de datos:** `inventario_papas_pv.csv` (huella MD5: `dd7ab1f3`, 2.152 muestras; 80 % entrenamiento / 20 % test estratificado con `SEMILLA = 42`)
- **Carpeta del Sprint 15:** https://github.com/cCoolBoox/IFCD107-alumnado/tree/main/sprints/S15

## Cómo ejecutar el Sprint 15 (paso a paso)
1. Abrir el cuaderno del Sprint 15 en Google Colab (o en entorno local con Python 3.10+ y `scikit-learn 1.6.1`).
2. Asegurarse de tener accesible el fichero `/inventario_papas_pv.csv` (o ajustar `RUTA` en el Paso 4).
3. Ejecutar las celdas de arriba abajo respetando `SEMILLA = 42` y la validación cruzada estratificada de 5 particiones (`StratifiedKFold(n_splits=5)`):
   - **Pasos 1 a 6:** Configuración, sistema de registro (`registro.csv`), partición 80/20, `Baseline` (`AUC = 0.500 ± 0.000`) y `RegresionLogistica` (`AUC = 0.716 ± 0.010`).
   - **Sprint 15 · Paso 2:** Experimentos por integrante del equipo (`Francis`, `Miguel`, `Cristina`, `Andrii` y `Anzhela`).
   - **Sprint 15 · Paso 3:** Comprobación de las 5 preguntas antifugas, simulación de fuga controlada (`LogisticaConFuga` con `quimico_revelador`, `AUC = 0.965 ± 0.005`) y limpieza del registro.
   - **Sprint 15 · Paso 4:** Comparativa sin tocar test, regla de solape, gráfico de barras de error y generación de `justificacion_candidato.md`.
   - **Paso 9:** Evaluación única del candidato ganador (`RandomForest_prof6`) en el conjunto de test (`AUC = 0.8150`) y matriz de confusión.
4. Revisar `justificacion_candidato.md`, `registro.csv` y las 5 hojas individuales (`autoevaluacion_*.md`) en `sprint-15/`.

## Resumen de resultados (Sprint 15)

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

## Uso de IA en este sprint
- **Qué pedimos a la IA:** estructura del pipeline de validación cruzada, registro automático en `registro.csv`, simulación de variable con fuga y redacción base de `justificacion_candidato.md` y hojas de autoevaluación.
- **Qué comprobamos a mano:** ejecutamos todo el cuaderno de arriba abajo con `SEMILLA = 42`, verificamos que `X_test` e `y_test` no se usaran hasta el Paso 9, comprobamos la réplica exacta entre Francis y Anzhela (`0.832 ± 0.019`) y auditamos los duplicados en `registro.csv`.
- **Qué cambiamos:** corregimos la coherencia entre la elección del candidato (`RandomForest_prof6` frente a `HistGradientBoosting`) y las métricas reales obtenidas en validación cruzada y test.

## Revisión con la rúbrica (Sprint 15)
- **Corrección técnica (Nivel 4):** pipeline con `ColumnTransformer` dentro de cada *fold*, comparación justa bajo `roc_auc` con `SEMILLA = 42`, simulación de fuga y evaluación única sobre test (`AUC = 0.8150`).
- **Reproducibilidad (Nivel 4):** versiones del entorno registradas, huella de datos (`dd7ab1f3`), `registro.csv` completo y réplica verificada al tercer decimal.
- **Análisis y comunicación al cliente (Nivel 4):** selección justificada por rendimiento y estabilidad (`± 0.0141`) en `justificacion_candidato.md` y matriz de confusión clara (`Sana (0)` vs `Enferma (1)`).
- **IA responsable (Nivel 4):** auditoría de las 5 preguntas de fugas de datos, exclusión explícita de variables identificadoras (`archivo`, `subcarpeta`, `clave_hoja`) y declaración transparente del uso de IA.
