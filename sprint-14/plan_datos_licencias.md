# Plan de datos y licencias · Equipo 5 Green (Actualizado S15)

**Proyecto:** ¿Hoja sana o enferma, y cuándo no fiarnos del modelo? Papas · **Responsable de datos:** Andri · **Última actualización:** 03/12/2026

> Sin licencia clara no hay proyecto (R2). Este proyecto utiliza exclusivamente datos reales; los cuadernos prohíben el uso de datos sintéticos.

## 1. Inventario de fuentes y contraste de licencia

| ID | Nombre del conjunto | Fuente / enlace original | Fecha de descarga | Licencia contrastada y condiciones | ¿Permite uso académico / redistribución? | Formato y tamaño | ¿Datos personales? |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| D1 | PlantVillage-Dataset (subconjunto patata: `Potato___healthy`, `Potato___Early_blight`, `Potato___Late_blight`) | Repositorio GitHub: [https://github.com/spMohanty/PlantVillage-Dataset](https://github.com/spMohanty/PlantVillage-Dataset) (dataset original: Hughes & Salathé, 2015, *PlantVillage*) | 27/11/2026 (descargado vía `git sparse-checkout` en `01_eda.ipynb` y `02_baseline.ipynb`) | **CC BY 4.0 (Dominio Público)** según la declaración original de los autores (verificada también como CC BY-SA 4.0 en Mendeley Data), lo que permite usar, modificar y redistribuir sin restricciones. Se deja constancia de esta verificación ya que el repositorio de GitHub carece de un archivo `LICENSE` estándar en la raíz. | **Sí para uso académico y entrenamiento** citando la fuente; **no subimos las imágenes crudas a nuestro GitHub** (solo los cuadernos y el CSV resumen `datos/inventario_papas_pv.csv`). | Imágenes JPG RGB (`256×256` px; **2.152 imágenes** pertenecientes a **536 hojas físicas** en las 3 clases de patata) | No |

**Declaración explícita sobre datos sintéticos:**
- El dataset único y real del proyecto es **`PlantVillage-Dataset` (`https://github.com/spMohanty/PlantVillage-Dataset`)**, descargado mediante `git sparse-checkout` en `01_eda.ipynb` y `02_baseline.ipynb`, junto con su mapeo oficial de hojas físicas (`leaf-map.json`).
- Ambos cuadernos detienen su ejecución automáticamente (`assert`) si no encuentran los datos reales, garantizando que **nunca se utilizan datos sintéticos** en ninguna fase del proyecto.

## 2. Descripción de las variables (diccionario de datos)

| Variable | Tipo | Unidad | Significado | Valores válidos | % nulos |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `archivo` | texto (`str`) | — | Nombre del fichero de imagen en `PlantVillage-Dataset` (excluida de `X`) | `.JPG`, `.jpg` | 0 % |
| `subcarpeta` | categórica (`str`) | — | Nombre de la subcarpeta original de `PlantVillage-Dataset` (excluida de `X`) | `Potato___healthy`, `Potato___Early_blight`, `Potato___Late_blight` | 0 % |
| `clave_hoja` | categórica (`str`) | — | Identificador único de la hoja física extraído de `leaf-map.json` (usado para agrupar particiones; excluida de `X`) | 536 identificadores únicos (ej. `Potato___healthy:::16.0`) | 0 % |
| `hoja_enferma` | binaria (`int`) | `0` / `1` | Variable objetivo tras reducción binaria (`0` = `Potato___healthy`, `1` = `Early_blight` o `Late_blight`) | `0` (sana) o `1` (enferma) | 0 % |
| `ancho` / `alto` | entero (`int`) | píxeles (`px`) | Dimensiones espaciales de la imagen | `256 × 256` px (100 % uniforme) | 0 % |
| `brillo` | numérico (`float`) | `[0, 1]` | Media normalizada de intensidad RGB (`mean([R, G, B])`) | `[0.316, 0.630]` (`< 0.20` o `> 0.85` marca baja fiabilidad) | 0 % |
| `contraste` | numérico (`float`) | `[0, 1]` | Desviación estándar normalizada de intensidad RGB | `[0.104, 0.277]` (`< 0.10` marca baja fiabilidad) | 0 % |
| `verdor` | numérico (`float`) | `[-1, 1]` | Índice cromático `(G - R) / (G + R + 1e-5)` | `[-0.097, 0.097]` | 0 % |
| `md5` | texto (`str`) | hash hex | Huella MD5 del archivo de imagen para detectar duplicados exactos | Hash hexadecimal de 32 caracteres | 0 % |
| `origen` | categórica (`str`) | — | Etiqueta de trazabilidad del origen real del dato | `'PlantVillage-Dataset (real)'` | 0 % |

## 3. Informe de calidad del dato (resumen real del EDA)

| Aspecto | Hallazgo real | Acción tomada y justificación |
| :--- | :--- | :--- |
| **Nulos y corruptos** | **0** valores nulos en metadatos y **0** ficheros corruptos entre las 2.152 imágenes. | Validación automática de integridad al leer cada imagen con `PIL.Image` y conversión explícita a RGB. |
| **Duplicados** | **0** duplicados de fila y **0** imágenes idénticas detectadas mediante hash `md5` del fichero. | Verificación sistemática por hash `md5` antes de exportar `datos/inventario_papas_pv.csv`. |
| **Agrupación por hoja física** | Las **2.152 imágenes** salen de solo **536 hojas físicas distintas** (~4 fotos por hoja: 534 hojas con 4 fotos, 1 hoja con 7 fotos y 1 hoja con 9 fotos; 0 hojas con clases mezcladas). | **Hallazgo crítico:** usar `StratifiedGroupKFold` agrupando por `clave_hoja` para evitar fuga de datos entre entrenamiento y validación/test. |
| **Valores imposibles / outliers** | **0** imágenes (0,0 %) con bajo contraste (`< 0,10`) y **0** imágenes (0,0 %) con brillo extremo (`< 0,20` o `> 0,85`) debido a la iluminación controlada de laboratorio de PlantVillage. | Se mantiene la regla de calidad visual para producción en campo y se complementa la regla `no_fiable` con la zona de probabilidad dudosa (`[0.35, 0.65]`). |
| **Formatos y tipos** | **2.152** imágenes RGB uniformes (`256×256` px en `raw/color/`) y variables numéricas derivadas (`brillo`, `contraste`, `verdor`). | Conversión explícita a formato RGB, validación de dimensiones (`256 × 256`) y escalado con `StandardScaler` dentro de `Pipeline`. |
| **Sesgo de muestreo** (¿quién o qué falta?) | `PlantVillage-Dataset` contiene hojas individuales fotografiadas sobre fondo liso en condiciones controladas; faltan variedades locales de papa canaria, hojas en planta entera y condiciones de campo (niebla, sombra, tierra volcánica). | Documentar el límite «no es papa» y el dominio de laboratorio en `ficha_proyecto.md`, y realizar prueba fuera de `PlantVillage` en S16. |
| **Desequilibrio de clases** | Clase `enferma (1)`: **92,9 %** (**2.000** imágenes; **500** hojas: 250 `Early_blight` y 250 `Late_blight`) frente a clase `sana (0)`: **7,1 %** (**152** imágenes; **36** hojas). | Usar partición estratificada agrupada, seleccionar modelos mediante `ROC-AUC` y auditar el impacto real con `F1_macro` y `Recall_sana`. |
| **Fuga de datos potencial** | Las columnas `subcarpeta`, `archivo` y `clave_hoja` contienen información directa o indirecta de la etiqueta (`healthy` / `blight`), y existen varias tomas por hoja. | Excluir `archivo`, `subcarpeta` y `clave_hoja` de las variables predictoras `X`; usar `clave_hoja` únicamente como grupo en `StratifiedGroupKFold`. |

## 4. Linaje del dato (de dónde viene y qué le hemos hecho)

```
1. Fuente original: https://github.com/spMohanty/PlantVillage-Dataset (raw/color/Potato___* y leaf-map.json)
   ↓
2. Descarga automática: git sparse-checkout integrado en 01_eda.ipynb y 02_baseline.ipynb (filtra únicamente las 3 carpetas Potato___* y leaf-map.json)
   ↓
3. Reducción de clases y extracción de características (01_eda.ipynb): Potato___healthy -> 0 (sana); Potato___Early_blight y Potato___Late_blight -> 1 (enferma); cruce con leaf-map.json (clave_hoja), verificación MD5 y cálculo de brillo, contraste y verdor -> datos/inventario_papas_pv.csv
   ↓
4. Partición agrupada por hoja y baselines (02_baseline.ipynb, SEMILLA=42): StratifiedGroupKFold (70% train / 15% val / 15% test) -> Dummy, regla de verdor (< 0.0288), Regresión Logística y regla de fiabilidad
   ↓
5. Experimentación y selección de candidato (Colab Sprint 15, SEMILLA=42): comparación de modelos tabulares y auditoría de fugas (StratifiedGroupKFold por clave_hoja) -> RandomForest_prof6_Agrupado exportado en modelo_candidato.joblib y metadatos.json
```

- **Cuadernos de descarga y preparación:** `01_eda.ipynb` y `02_baseline.ipynb` (mediante `git sparse-checkout`).  
- **Huella (hash) del conjunto tabular (`inventario_papas_pv.csv`):** `dd7ab1f3` (registrada en `metadatos.json` y `registro.csv`).  
- **¿Se puede recrear todo desde el README?** **Sí**, ejecutando `01_eda.ipynb`, `02_baseline.ipynb` y el cuaderno del Sprint 15 con `SEMILLA = 42` y las versiones registradas (`Python 3.13.18`, `numpy 2.4.6`, `pandas 2.2.3`, `scikit-learn 1.6.1`).

## 5. Partición y umbral de éxito

- **Estrategia:** partición estratificada y agrupada por hoja física (`StratifiedGroupKFold`, `random_state=42`) usando `clave_hoja` como grupo, garantizando que todas las fotografías de una misma hoja pertenezcan al mismo subconjunto.  
- **Tamaños:**
  - En **Sprint 14 (`02_baseline.ipynb`):** entrenamiento **71,9 %** (1.548 imágenes / 385 hojas) · validación **14,1 %** (304 imágenes / 76 hojas) · test reservado **13,9 %** (300 imágenes / 75 hojas).
  - En **Sprint 15:** entrenamiento **80 %** (1.721 imágenes) · test cerrado **20 %** (431 imágenes), con validación cruzada agrupada de 5 folds (`StratifiedGroupKFold(n_splits=5)`).
- **Métricas y umbral de éxito:**
  - **`ROC-AUC` (métrica de selección en S15):** superar claramente al azar (`0.500`) y a los modelos lineales (`0.716`), logrando **`0.840 ± 0.019`** en validación cruzada agrupada y **`0.815`** en test cerrado con el modelo candidato (`RandomForest_prof6_Agrupado`).
  - **`F1_macro` y `Recall_sana` (métricas de control de desbalanceo):** monitorizar la capacidad real de detección de la clase minoritaria `sana` (7,1 % del dataset), dejando documentado que con umbral estándar (`0.50`) el `F1_macro` se sitúa en **`~0.48`** y se optimizará mediante ajuste de umbral en S16.
  - **Tasa de error `< 10 %`** en el subconjunto marcado como **fiable** tras aplicar el filtro de incertidumbre (`probabilidad` fuera de `[0.35, 0.65]`, `contraste >= 0.10` y `0.20 <= brillo <= 0.85`).

## 6. Privacidad y RGPD

- **¿Hay datos personales?** **No.**  
- **¿Hay datos de menores, salud, biometría u otras categorías especiales?** **No** (imágenes de hojas vegetales).  
- **Datos que no subiremos al repositorio (en `.gitignore`):** `datos/`, `data/`, `PlantVillage-Dataset/`, `*.jpg`, `*.png`, `*.h5`, `*.pt`.

## 7. Atribución y cita (pegar tal cual en la memoria)

> Mohanty, S. P., Hughes, D. P., & Salathé, M. (2016). *Using Deep Learning for Image-Based Plant Disease Detection*. Frontiers in Plant Science, 7:1419. Repositorio de datos *PlantVillage-Dataset*: [https://github.com/spMohanty/PlantVillage-Dataset](https://github.com/spMohanty/PlantVillage-Dataset) (consultado el 27/11/2026; sujeto a los términos y licencia indicados en el repositorio original).

