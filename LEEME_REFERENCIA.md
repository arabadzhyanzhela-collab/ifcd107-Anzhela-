# Versión de referencia de los Sprints 14 y 15 · qué es y qué hacer con ella

Versión de referencia de los Sprints 14 y 15 del equipo 5 Green, rehecha **desde cero** el 04/12/2026 por el docente con ayuda de un asistente de IA. Se preparó en la rama `referencia-s14-s15`, ya fusionada en `main`. No es trabajo del equipo: es un punto de partida correcto para que el equipo lo ejecute, lo entienda, lo firme y siga con el Sprint 16.

## Qué se ha rehecho
| Fichero | Qué cambia |
|---|---|
| `sprint-14/descargar_datos.py` | Versión fija de la fuente, descarga también las fotos con el fondo en negro, comprueba huella y **licencia (CC BY-SA 3.0)** |
| `sprint-14/01_eda.ipynb` | Nuevo. Inventario con medidas de la foto, de la hoja y del fondo; informe de calidad; **fija y guarda el reparto por hoja**; hallazgo: el fondo delata la clase |
| `sprint-14/02_baseline.ipynb` | Nuevo. Métrica y umbral escritos antes de medir; baselines con medidas de la hoja; primera regla de «no fiarse» |
| `sprint-14/ficha_proyecto.md`, `plan_datos_licencias.md`, `backlog_y_sprints.md`, `riesgos_eticos.md` | Rehechos con la plantilla del curso y con las cifras de los cuadernos |
| `data/inventario_papas_pv.csv`, `data/particion_hojas.csv` | Nuevos. Los generan los cuadernos |
| `sprint-15/03_modelos.ipynb` | Nuevo. 28 pruebas con los mismos 6 pliegues por hoja, comprobación de fugas, elección con regla escrita antes, test una vez |
| `sprint-15/registro.csv`, `modelo_candidato.joblib`, `metadatos.json`, `explicacion_modelo.png` | Los genera el cuaderno |
| `sprint-15/justificacion_candidato.md`, `sprint-15/README.md` | Rehechos |
| `README.md`, `requirements.txt`, `data/README.md` | Rehechos, con todas las versiones fijadas |

## Los errores que corrige
1. **La métrica se cambió después de ver los resultados** (de F1 macro a «AUC mayor que 0,5»). Se recupera la de la ficha original.
2. **Las medidas se tomaban en la foto entera**, y en PlantVillage el fondo delata la clase. Ahora se miden solo en la hoja, y hay una prueba que lo vigila.
3. **El reparto cambiaba** entre el Sprint 14 y el 15 y de una versión de scikit-learn a otra. Ahora es un fichero.
4. **Se hicieron ajustes mirando el test.** Ahora el test se carga una sola vez, después de elegir.
5. **La licencia estaba mal** (ni 4.0 ni dominio público: CC BY-SA 3.0).
6. **La red neuronal «no funcionaba»** por la parada temprana, no porque no sirviera.
7. **Documentos que no coincidían** entre sí ni con los cuadernos (cifras, roles, rutas de Colab, modelo descrito).

## Qué se ha quitado (sigue en el historial de Git)
- `sprint-14/02b_fotos_reales.ipynb`, sus dos gráficos, `informe_fotos_reales.json` y `sprint-14/test_real/`: la prueba con 5 fotos de internet sin licencia, hecha con el baseline antiguo. Hay que repetirla en el Sprint 16 con fotos propias.
- `sprint-15/revisar04/`: la revisión que el equipo subió el 04/12, que seguía con las medidas de la foto entera.
- `sprint-14/inventario_papas_pv.csv`: sustituido por el de `data/`.
- «Técnica de explicación 301126.ipynb» no se borra: pasa de `sprint-14/` a `notebooks/`, porque no es un entregable del Sprint 14.

## Qué NO se ha tocado y tiene que hacer el equipo
- **Las autoevaluaciones** de los dos sprints: son las antiguas y hablan del modelo anterior.
- **Firmar el registro:** las 28 filas están a nombre de «referencia». Cada persona tiene que ejecutar su bloque de `03_modelos.ipynb` y poner su nombre.
- **Las dos «Revisión con la rúbrica»** (README y justificación), la retrospectiva del Sprint 15 y las firmas de la ficha.
- **Los roles:** se han dejado los de la ficha para el Sprint 14; la rotación está por confirmar.
- **Commits de cada persona.**

## Lo que deja pendiente para el Sprint 16
- **Separar la hoja del fondo en una foto nueva** (riesgo R-06). El modelo solo vale con medidas de la hoja y PlantVillage trae el recorte hecho; el demostrador tendrá que hacerlo.
- **Las hojas sanas:** el candidato reconoce 3 de cada 4, y el aviso de «no fiarse» no las protege todavía.
- **Probar con fotos propias**, con licencia clara.
