# Error reproducido · 5 Green · el demostrador no avisa de que la imagen no es una hoja de patata

Fecha: 13/12/2026 · Repo: `arabadzhyanzhela-collab/ifcd107-Anzhela-` · `main` en `bc518ba` (13/12, 11:50 UTC) · Linux, Python 3.13, `pytest` 6 pasan.
Estado: **error del equipo, sin arreglar a propósito** (decisión del docente: se documenta tal cual).

## Qué se vio
El docente subió `Educam.png` (un logo, 1849 × 1038 px) al demostrador Streamlit. La app midió brillo 242,17, contraste 18,87 y verdor −7,54, y mostró **«Probabilidad de enfermedad 93 %»** con el estado «NO FIABLE (REVISAR)». El aviso habla solo de bajo contraste, iluminación extrema o zona dudosa. En ningún sitio dice que la imagen no es una hoja.

## Reproducción (sin interfaz: `logica.predecir_hoja` y la API con las mismas medidas)
Ejecutado desde `sprint-16/Hoja sana o emferma/Sprint16/demostrador/`:

| Entrada | Probabilidad | Nivel | Estado de confianza |
|---|---|---|---|
| Medidas del logo de la captura (1849×1038, brillo 242,17, contraste 18,87, verdor −7,54) | 0,927 | enferma (alerta alta) | NO FIABLE, **solo** por «iluminación extrema (brillo fuera de [45, 215])» |
| Mismo logo con brillo 200 | 0,927 | enferma (alerta alta) | **FIABLE** |
| Gris liso con contraste 30 | 0,861 | enferma (alerta alta) | **FIABLE** |
| Verde liso (60, 140, 50) | 0,999 | enferma (alerta alta) | NO FIABLE, solo por contraste < 15 |
| Blanco liso | 0,909 | enferma (alerta alta) | NO FIABLE, solo por contraste < 15 |

La API (`POST /predecir`, FastAPI) con el logo y brillo 200 devuelve 200, `probabilidad 0.927`, `fiabilidad "FIABLE"`.

Conclusión: el 93 % de la captura sale de las cinco medidas de la imagen completa, sin ninguna comprobación de que sea una hoja. El aviso «NO FIABLE» apareció de casualidad (brillo 242 > 215). Con otro brillo el mismo logo se habría dado por «FIABLE».

Límite de esta reproducción: no abrí la interfaz de Streamlit; usé la lógica y la API con las medidas que muestra la captura.

## Causa en el código
- `app.py`: `extraer_caracteristicas_imagen` calcula ancho, alto, brillo, contraste y verdor de **cualquier** imagen y llama a `predecir_hoja`. No mira si hay hoja.
- `logica.py`: `validar_hoja` solo comprueba rangos numéricos amplios (ancho 64–4096, brillo 0–255, contraste 0–128, verdor −100–100). `evaluar_fiabilidad` marca NO FIABLE por zona dudosa (0,35–0,65), contraste < 15 o brillo fuera de 45–215. Nada detecta una imagen distinta a las de entrenamiento.
- El modelo se entrenó con 2.152 fotos de PlantVillage, todas de 256 × 256 con fondo. Aun así acepta tamaños de hasta 4096 y los pasa al modelo.

## Lo que el equipo ya sabía
`sprint-16/model_card.md` («Cuándo no fiarse») y `sprint-16/README.md` (límites) reconocen que con tomatera, vid, platanera, suelo o mano el modelo da entre 0,71 y 0,99 de «enferma» y que el aviso no lo detecta. Es una limitación declarada, no implementada.

## Lo que pedía el curso (`cCoolBoox/IFCD107-alumnado`, sprint S16)
- `3_Reto/1_Trabajar/plantillas/demostrador/README_demostrador.md`, «Qué adaptar»: para imágenes, mostrar clase, confianza y **aviso «fuera de distribución»**.
- `3_Reto/3_Consultar/Reto_Sprint_16_paso_4.md`: «si es de imágenes, avisar de que una imagen rara queda fuera de lo que conoce».
- `README.md` de S16: demostrador con «validación de entradas, aviso de incertidumbre y plan B».
- `S14/.../plantilla_registro_riesgos_eticos.md`: «¿Qué ocurre con entradas fuera de distribución…?».
No hay un test de ejemplo ni un criterio de rúbrica que lo exija de forma expresa.

## Cómo se arreglaría (no aplicado)
1. Comprobar que las medidas caen dentro del rango visto en entrenamiento (tamaño 256 × 256, brillo, contraste y verdor), también en la API.
2. Calcular la fracción de píxeles con color de planta (tono verde-amarillo con saturación mínima). En PlantVillage ronda 0,12–0,73 (media 0,52); un logo crema da casi 0 y un verde liso, casi 1.
3. Si falla, no mostrar el porcentaje y decir: «La imagen no parece una hoja de patata; no se da diagnóstico».
4. Tests con un logo, un verde liso y una foto no vegetal, y medir cuántas hojas reales se rechazan por error.
Aun así, una hoja de otro cultivo o césped pasaría: el color no distingue la patata de otras plantas.
