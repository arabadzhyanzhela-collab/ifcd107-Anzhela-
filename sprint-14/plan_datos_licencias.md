# Plan de datos y licencias · Equipo 5 Green

**Proyecto:** ¿Hoja de papa sana o enferma, y cuándo no fiarnos del modelo? · **Responsable de datos:** Andrii · **Última actualización:** 04/12/2026

> Sin licencia clara no hay proyecto (R2). Este proyecto usa solo datos reales.

## 1. Inventario de fuentes
| ID | Nombre del conjunto | Fuente / enlace | Fecha de descarga | Licencia | ¿Permite uso académico / redistribución? | Formato y tamaño | ¿Datos personales? |
|---|---|---|---|---|---|---|---|
| D1 | PlantVillage-Dataset, carpetas de papa (`Potato___healthy`, `Potato___Early_blight`, `Potato___Late_blight`), en color y con el fondo en negro | https://github.com/spMohanty/PlantVillage-Dataset, versión `7f7ecc7` (commit del 05/02/2026) | 04/12/2026, con `sprint-14/descargar_datos.py` | **CC BY-SA 3.0** | Sí a las dos cosas, citando a los autores y compartiendo con la misma licencia lo que se redistribuya | 2.152 fotos JPG de 256 × 256 px en color y sus 2.152 recortes; unos 75 MB | no |

**Cómo se comprobó la licencia.** El repositorio de la fuente no tiene fichero `LICENSE`. La licencia está declarada en su fichero `README_HF.md` (línea `license: cc-by-sa-3.0`). `descargar_datos.py` y `01_eda.ipynb` leen esa línea en cada ejecución y se detienen si cambia. Las versiones anteriores de este plan decían «CC BY-SA 4.0», «CC BY 4.0» y «dominio público»: ninguna de las tres era correcta.

**Qué obliga a hacer la licencia.**
- Citar a los autores (apartado 7) en el README, la memoria y la presentación.
- Las fotos **no se suben** al repositorio: se descargan con el script.
- Las tablas que salen de las fotos (`data/inventario_papas_pv.csv` y `data/particion_hojas.csv`) sí se suben, con la cita y con la misma licencia CC BY-SA 3.0 (`data/README.md`).

## 2. Descripción de las variables (diccionario de datos)
Fichero `data/inventario_papas_pv.csv`: una fila por foto, 2.152 filas y 17 columnas, sin nulos.

| Variable | Tipo | Unidad | Significado | Valores válidos | % nulos |
|---|---|---|---|---|---|
| `archivo` | texto | — | Nombre del fichero de la foto. No es variable de entrada | 2.152 nombres distintos | 0 % |
| `subcarpeta` | categoría | — | Carpeta original (sana, tizón temprano o tizón tardío). Lleva la respuesta: no es variable de entrada | 3 valores | 0 % |
| `hoja_enferma` | entero | 0 / 1 | **Objetivo.** 0 = sana, 1 = enferma (tizón temprano o tardío) | 0, 1 | 0 % |
| `clave_hoja` | texto | — | Hoja física a la que pertenece la foto (`leaf-map.json`). Solo se usa para repartir | 536 valores | 0 % |
| `ancho`, `alto` | entero | píxeles | Tamaño de la foto | 256 × 256 en todas | 0 % |
| `md5` | texto | — | Huella del fichero, para detectar fotos idénticas | 32 caracteres | 0 % |
| `brillo`, `contraste`, `verdor` | número | 0 a 1 (verdor: −1 a 1) | Medidas de la **foto entera**. Solo para la regla de calidad de la foto y para comparar | brillo 0,32 a 0,63 · contraste 0,10 a 0,28 · verdor −0,10 a 0,10 | 0 % |
| `brillo_hoja`, `contraste_hoja`, `verdor_hoja` | número | 0 a 1 (verdor: −1 a 1) | Las mismas medidas **solo en la hoja**. **Son las variables de entrada de los modelos** | brillo 0,22 a 0,61 · contraste 0,06 a 0,23 · verdor −0,08 a 0,24 | 0 % |
| `brillo_fondo`, `contraste_fondo`, `verdor_fondo` | número | 0 a 1 (verdor: −1 a 1) | Las mismas medidas **solo en el fondo**. Solo para vigilar la fuga del fondo | brillo 0,35 a 0,74 · contraste 0,06 a 0,31 · verdor −0,12 a 0,03 | 0 % |
| `frac_hoja` | número | 0 a 1 | Parte de la foto que ocupa la hoja | 0,24 a 0,73 | 0 % |

- **Brillo:** media de los tres colores. **Contraste:** desviación típica de los colores. **Verdor:** `(G − R) / (G + R)`, positivo si domina el verde.
- La hoja se separa del fondo con la copia de cada foto que trae PlantVillage con el fondo en negro (`raw/segmented`).

Fichero `data/particion_hojas.csv`: una fila por hoja (536), con `clave_hoja`, `hoja_enferma`, `n_fotos`, `pliegue` (0 a 6) y `conjunto` (`entrenamiento`, `validacion` o `test`).

## 3. Informe de calidad del dato (resumen del EDA)
| Aspecto | Hallazgo | Acción tomada y justificación |
|---|---|---|
| Nulos | Ninguno en las 17 columnas; ninguna foto ilegible | Nada que limpiar |
| Duplicados | Ninguna fila repetida ni foto idéntica (huella md5). Pero las 2.152 fotos son de 536 hojas: 534 hojas con 4 fotos, una con 7 y una con 9 | Reparto **por hoja**: todas las fotos de una hoja van al mismo conjunto |
| Valores imposibles / outliers | Ninguna medida fuera de su rango. Ninguna foto con poco contraste (< 0,10) ni con brillo extremo (< 0,20 o > 0,85) | La regla de calidad de la foto no se activa nunca con estos datos: el aviso de «no fiarse» necesita además la duda del modelo |
| Formatos y tipos | Todas las fotos en color y de 256 × 256 px. La hoja ocupa de media el 51 % de la foto (entre el 24 % y el 73 %) | Nada que convertir |
| **Sesgo de muestreo** | Fotos de laboratorio: una hoja suelta sobre una mesa. Faltan hojas en la planta, variedades canarias y otras enfermedades. No hay fecha ni lugar | Límites escritos en la ficha y en los riesgos (R-02, R-03); prueba con fotos propias en el Sprint 16 |
| Desequilibrio de clases | 92,9 % de fotos enfermas (2.000) y 7,1 % sanas (152). Solo 36 hojas sanas | Métrica F1 macro y acierto en sanas aparte; se prueba a dar más peso a las sanas |
| **Fuga de datos potencial** | (1) Fotos de la misma hoja en dos conjuntos. (2) El nombre del fichero y la carpeta llevan la respuesta. (3) **El fondo delata la clase:** midiendo solo el fondo, el verdor separa sanas de enfermas con AUC 0,86 (en la hoja, 0,94) | (1) Reparto por hoja. (2) Fuera de las variables. (3) Los modelos usan solo las medidas de la hoja; en el Sprint 15 se prueba un modelo que solo ve el fondo |

## 4. Linaje del dato (de dónde viene y qué le hemos hecho)
```
Fuente: github.com/spMohanty/PlantVillage-Dataset, versión 7f7ecc7
   → descarga de las carpetas de papa (color y recorte), leaf-map.json y README_HF.md   [sprint-14/descargar_datos.py]
   → comprobación: 152 + 1.000 + 1.000 fotos de cada tipo, huella del contenido y licencia
   → inventario: una fila por foto, con las medidas de la foto, de la hoja y del fondo      [sprint-14/01_eda.ipynb → data/inventario_papas_pv.csv]
   → reparto por hoja en 7 trozos: test, validación y entrenamiento                         [sprint-14/01_eda.ipynb → data/particion_hojas.csv]
   → baseline                                                                               [sprint-14/02_baseline.ipynb]
   → modelos, candidato y test                                                              [sprint-15/03_modelos.ipynb]
```
- Script de descarga / preparación: `sprint-14/descargar_datos.py`.
- **Huella (hash) del conjunto final:** inventario `3ef955b5` · reparto `3136f8fa` (primeros 8 caracteres del SHA-256 de cada fichero). Huella de las fotos descargadas: en `descargar_datos.py`.
- ¿Se puede recrear todo desde el README? **Sí.** Comprobado el 04/12/2026 desde un clon limpio con las versiones de `requirements.txt`: el inventario y el reparto salen idénticos.

## 5. Partición de datos
- **Estrategia:** por grupos. El grupo es la hoja (`clave_hoja`), porque hay varias fotos de cada una. Estratificada: la misma proporción de sanas y enfermas en cada trozo. `StratifiedGroupKFold` con 7 trozos y semilla 42.
- **Tamaños:**

| Conjunto | Trozos | Fotos | Hojas | Fotos sanas (hojas) |
|---|---|---|---|---|
| Entrenamiento | 2 a 6 | 1.548 (71,9 %) | 385 | 120 (28) |
| Validación | 1 | 304 (14,1 %) | 76 | 16 (4) |
| Test | 0 | 300 (13,9 %) | 75 | 16 (4) |

  **El test no se toca hasta que haya un modelo candidato**, y entonces se mira una sola vez. En el Sprint 15 los trozos 1 a 6 se turnan para hacer de validación (validación cruzada de 6 pliegues), para no depender de las 4 hojas sanas de un solo trozo.
- **Justificación de por qué evita fugas:** ninguna hoja está en dos conjuntos (lo comprueba una aserción en cada cuaderno). El reparto se fija en el EDA **antes** de mirar qué medidas separan las clases, y ese análisis usa solo el entrenamiento.
- **Por qué se guarda en un fichero:** con la misma semilla, `StratifiedGroupKFold` reparte distinto de una versión de scikit-learn a otra (comprobado con la 1.6.1 y la 1.9.1). Con el fichero, todo el equipo compara con las mismas hojas.
- **Límite conocido:** el test y la validación solo tienen 4 hojas sanas cada uno. Cualquier cifra sobre hojas sanas medida ahí tiene mucho margen de error.

## 6. Privacidad y RGPD
- ¿Hay datos personales? **No.** Son fotos de hojas, sin personas, sin lugar y sin fecha.
- ¿Hay datos de menores, salud, biometría u otras categorías especiales? **No.**
- Datos que **no** subiremos al repositorio: las fotos de PlantVillage (`data/PlantVillage-Dataset/`, en `.gitignore`) y cualquier foto sin licencia clara. Las fotos propias del Sprint 16 no deben mostrar personas ni llevar la ubicación en sus metadatos.

## 7. Atribución y cita (pegar tal cual en la memoria)
> Mohanty, S. P., Hughes, D. P. y Salathé, M. (2016). *Using Deep Learning for Image-Based Plant Disease Detection*. Frontiers in Plant Science, 7:1419. Datos: *PlantVillage-Dataset*, https://github.com/spMohanty/PlantVillage-Dataset (versión `7f7ecc7`, consultada el 04/12/2026). Licencia CC BY-SA 3.0.
