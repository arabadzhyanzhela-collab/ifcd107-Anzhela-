# Instrucciones para el equipo 5 Green · cierre de la entrega S16 · 11/12/2026

**Hora límite para subir cambios: 13:45.** A las 14:00 el docente crea la etiqueta `v1.0-entrega`; lo que se suba después no entra. La entrega termina a las 14:30.

## Qué ha pasado y qué ya está hecho

El docente ha revisado la entrega y ha subido a `main` (commits `c54a782` y `9323770`) estos arreglos. **No hay que repetirlos:**

- El demostrador daba la misma respuesta a cualquier hoja (el modelo se entrenó con medidas en escala 0–1 y la app las enviaba en 0–255). Ya está corregido.
- El test se había repartido por foto, no por hoja (fuga entre fotos). Ya usa `data/particion_hojas.csv`.
- La app ya muestra «NO FIABLE» cuando toca, y hay 2 pruebas nuevas (ahora `pytest` da **6 pasan**).
- README de S16 rehecho (uno solo), sección 5 del README raíz con los comandos, `sprint-16/model_card.md` y el registro de riesgos con la Parte D rellena.
- **Las cifras honestas son más bajas** que las que teníais (AUC 0,737; F1 macro 0,561; solo 4 hojas sanas en el test). Las anteriores (0,837 y 0,602) venían de la fuga. No las volváis a poner en ningún documento.

## Antes de tocar nada (todas las personas)

```bash
git clone https://github.com/arabadzhyanzhela-collab/ifcd107-Anzhela-.git     # o, si ya lo tenéis: git pull origin main
cd ifcd107-Anzhela-
git log --oneline -3        # el último debe ser 9323770 «S16: README rehecho…»
```

**Importante:** si ya teníais el repo clonado, **no subáis nada antes de hacer `git pull origin main`**. Si no, vuestros cambios pisarán los arreglos. Subid cada cambio con **vuestra propia cuenta de GitHub**, en commits pequeños, y antes de cada `git push` haced `git pull --rebase origin main`.

No toquéis estos ficheros (ya están corregidos y cambiarlos rompería las cifras): `sprint-16/Hoja sana o emferma/Sprint16/demostrador/*`, `modelo/*`, los cuadernos `04_…` y `S16_01_…`, `tests/*`. **No ejecutéis** las celdas A4, A9 y A11 de `S16_01_demostrador_patatas.ipynb`: reescriben `logica.py`, `app.py` y `api.py`.

## Reparto

### Fran y Andrii · vídeo plan B (90 s) · hasta las 13:00

1. Hace falta **Python 3.13** (si solo tenéis 3.14, instalad 3.13: `winget install Python.Python.3.13` o desde python.org marcando «Add to PATH»).
2. Seguid el README (`sprint-16/README.md`, apartado «Cómo lanzar el demostrador»). Debe salir `6 passed` y la app en `http://localhost:8501`.
3. Grabad 90 s con este guion:
   - 0:00–0:10 qué hace y para quién (decir si la hoja de patata parece sana o enferma y avisar cuando no hay que fiarse; para quien cultiva o el técnico).
   - 0:10–0:35 subir una foto **sana** → «SANA».
   - 0:35–1:00 subir una foto **enferma** → «ENFERMA».
   - 1:00–1:20 poner **contraste 5** → «NO FIABLE: derivar a revisión humana», y explicar qué significa.
   - 1:20–1:30 la limitación: solo hojas de patata y el test tiene solo 4 hojas sanas.
   Fotos: con `python sprint-14/descargar_datos.py` se descargan las de PlantVillage (carpetas `Potato___healthy` y `Potato___Early_blight`).
4. Subid el vídeo a `sprint-16/Hoja sana o emferma/Sprint16/docs/demo.mp4` si pesa menos de 25 MB; si no, a un enlace que se abra **sin iniciar sesión** (probadlo en una ventana privada). Pasad el enlace o la ruta a Anzhela.

### Anzhela · enlaces y tabla de roles · de 13:00 a 13:30

1. Poned el enlace o la ruta del vídeo donde ponga **«(enlace pendiente)»**, en dos sitios: `sprint-16/README.md` (apartado «Cómo lanzar el demostrador») y `README.md` raíz (sección 5).
2. En `README.md` (raíz), sección **8. Equipo y contribuciones**, rellenad la tabla: sustituid «(por confirmar)» y «(por rellenar)» con el rol y la contribución real de cada persona.
3. Commit: `git add -A && git commit -m "README: enlace del vídeo y tabla de roles" && git pull --rebase origin main && git push`.

### Cristina · prueba en limpio y rúbrica · de 13:00 a 13:30

Sois la persona que **no escribió el README**, así que la prueba en limpio la hacéis vos.

1. En una carpeta **nueva y vacía** (no dentro de otro clon), clonad el repo y seguid el README de S16 al pie de la letra, sin atajos. Apuntad cualquier paso que falle o se entienda mal (con la hora).
2. Debe salir `6 passed`, la app debe abrir, una foto sana debe dar «SANA», una enferma «ENFERMA» y con contraste 5 «NO FIABLE».
3. Rellenad en `README.md` (raíz), sección **«Revisión con la rúbrica»**: vuestro nombre, la fecha (11/12/2026), un nivel de 1 a 4 por criterio con **una frase de lo que comprobasteis**, y «lo primero que mejoraríamos». Sed honestos: el test solo tiene 4 hojas sanas; «Corrección técnica» no es un 4.
4. Si algo falló en vuestra prueba, **decídselo al docente antes de las 13:30**.

### Miguel · comprobar que las cifras coinciden · de 12:30 a 13:15

1. Abrid `sprint-16/Hoja sana o emferma/Sprint16/demostrador/modelo/metadatos.json` y comprobad que `auc_test` es **0,737**, `f1_macro_test` **0,561** y `umbral_decision` **0,31**.
2. Comprobad que esos mismos números aparecen igual en `sprint-16/README.md`, `sprint-16/model_card.md` y en lo que devuelve la API (`/salud`) o la app.
3. Si algo no coincide, **no lo cambiéis vosotros**: decídselo al docente.

### Todas las personas (incluidas las anteriores) · autoevaluación · hasta las 13:30

Cada persona revisa **su** `sprint-16/autoevaluacion_nombre.md` y corrige lo que no sea cierto (el repo se evalúa, y las hojas tienen que decir lo que de verdad hay):

- **Andrii:** quitad «continuidad con el candidato de S15 (`RandomForest_prof6`)» y «test aislado agrupado por hoja»: el candidato de S15 es `Vecinos_15`, y el test no estaba agrupado por hoja hasta el arreglo de hoy. Si no habéis revisado el vídeo, no lo digáis.
- **Miguel:** igual que Andrii: «`X_test` aislado y agrupado por `StratifiedGroupKFold`» solo era cierto para la validación cruzada, no para el test. Poned las cifras nuevas (AUC 0,737; F1 0,561).
- **Cristina:** `validar_coherencia` y `mensaje_errores` están **solo en el cuaderno `S16_01`**, no en `logica.py`. Corregid el texto, o decid que están en el cuaderno.
- **Fran:** la app **no** usaba `st.error` para «NO FIABLE» (usa `st.warning`) y antes no mostraba nunca ese aviso; ahora sí. Corregid el texto. El vídeo: decid si está grabado.
- **Anzhela:** «instrucciones paso a paso desde cero» solo es cierto si alguien las probó (la prueba la hace Cristina); y no pongáis que se ejecutaron «todos los `assert`» si no es así.
- **Las cinco:** no pongáis «Sí» ni nivel 4 a lo que aún no está (vídeo, prueba en limpio, memoria). Si algo queda pendiente a la hora de entregar, decidlo tal cual.
- **Anexo B de coevaluación:** vuestras hojas llevan dentro la coevaluación (las cinco con 3-3-3-3-3). Es confidencial y **se entrega al docente, no se sube al repo**. Mandadla al docente por el canal que use (correo o plataforma) y **quitad esa sección del `.md`** antes de subir.
- Commit con vuestra cuenta: `git add sprint-16/autoevaluacion_nombre.md && git commit -m "Autoevaluación S16 corregida" && git pull --rebase origin main && git push`.

## Qué NO hay que hacer

- No volváis a entrenar el modelo, no cambiéis `app.py` ni `logica.py`.
- No pongáis cifras de antes de hoy (0,837 / 0,602 / 0,766).
- No crees la etiqueta `v1.0-entrega`: la crea el docente a las 14:00. Si subís algo después, decídselo para mover la etiqueta.
- No subáis nada con claves, datos personales ni ficheros pesados sueltos.

## Calendario

| Hora | Qué |
|---|---|
| ya | Todas: `git pull origin main` y leer estas instrucciones |
| hasta 13:00 | Fran y Andrii: vídeo |
| 12:30–13:15 | Miguel: comprobar cifras |
| 13:00–13:30 | Anzhela: enlaces y roles · Cristina: prueba en limpio y rúbrica |
| hasta 13:30 | Todas: autoevaluación corregida y anexo B enviado al docente |
| **13:45** | **Último push permitido** |
| 14:00 | El docente crea `v1.0-entrega` |
| 14:30 | Entrega |

Cualquier duda o fallo: avisad al docente en cuanto lo veáis, no esperéis al final.
