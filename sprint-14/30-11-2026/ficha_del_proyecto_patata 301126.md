# Ficha del proyecto · Equipo 5 Green

## 1\. Equipo y roles iniciales

- **Equipo:** 5 Green (Cristina, Miguel, Fran, Andri, Anzhela).  
- **Roles iniciales:** Scrum Master (Miguel), Responsable técnico (Fran), Responsable de datos (Andri), Responsable de IA responsable (Cristina) y Documentación/entrega (Anzhela), con rotación al cierre de cada sprint (S14 \-\> S15 \-\> S16 \-\> S17).

## 2\. Brief y pregunta de negocio

- **Brief elegido:** Salud de cultivos — Monitoreo de la salud de las plantas de papa o  patata (Solanum tuberosum ) (*«¿Hoja sana o enferma, y cuándo no fiarnos del modelo?»*).  
- **Pregunta de negocio (en una frase):** Ayudamos al personal técnico y agricultor de papas canarias a priorizar qué parcelas o plantas revisar o tratar con un modelo que distingue hojas sanas y enfermas e indica cuándo no fiarse de la predicción, medido con `F1_macro` y revisión humana en casos dudosos frente a un baseline simple.

## 3\. Cliente y decisión

- **Cliente:** agricultor o responsable técnico del cultivo de la papa o  patata.  
- **Decisión que apoya:** decidir qué zonas del cultivo revisar o proteger y qué fotos enviar a inspección humana cuando haya dudas.  
- **Qué pasa hoy sin el modelo:** la inspección visual manual en parcela exige más tiempo y puede verse afectada por el volumen de plantas o cambios de luz.

## 4\. Datos

- **¿Es legal usarla? (Licencia):** Licencia: CC BY-SA 4.0 Universal (Dominio Público), que permite copiar, modificar y usar los datos sin restricciones. El repositorio de GitHub no incluye un archivo LICENSE estándar en la raíz, por lo que conviene dejar anotado en plan\_datos\_licencias.md que la licencia CC BY-SA 4.0 proviene de la declaración original de los autores y está verificada explícitamente en su distribución oficial de Mendeley Data  
- (*Creative Commons Attribution-ShareAlike 3.0*)&nbsp;  
- **Fuente :** Repositorio oficial publicado en GitHub por Sharada P. Mohanty ([https\://github.com/spMohanty/PlantVillage-Dataset.git](https://github.com/spMohanty/PlantVillage-Dataset.git)), basado en el proyecto abierto PlantVillage (Penn State University y EPFL; publicación de referencia: Hughes & Salathé, 2015, arXiv:1511.08060). Para nuestro proyecto se usa exclusivamente la carpeta de imágenes originales a color (raw/color).  
- **Tamaño y periodo:** **Tamaño y periodo:** del total de 54.306 imágenes RGB de 14 cultivos en 38 categorías del repositorio, nuestro proyecto utiliza exclusivamente el subconjunto a color (`raw/color`) de hojas de papa o patata (\~2.152 imágenes de las clases `Potato___healthy`, `Potato___Early_blight` y `Potato___Late_blight`), reducidas a variable objetivo binaria (`hoja_enferma`: 0 sana / 1 enferma), junto con métricas básicas de imagen (`brillo`, `contraste`, `verdor`) y huella `md5`.  
- **Límites:** `PlantVillage-Dataset` no recoge por sí solo todas las variedades de papa o patata ni las condiciones de niebla, viento o suelo de todas las islas; por eso es clave indicar cuándo no fiarse del modelo.

## 5\. Métrica y baseline

- **Métrica de negocio:** reducción del tiempo de criba visual y menor riesgo de actuar a ciegas en imágenes dudosas de papas canarias.  
- **Partición (fijada antes de ver resultados):** estrategia aleatoria estratificada (`stratify=y`, `SEMILLA = 42`), deduplicando previamente por `md5`, dividida en **70 % entrenamiento · 15 % validación · 15 % test** (el conjunto de test no se toca hasta tener el modelo candidato definitivo).  
- **Métrica técnica:** `F1_macro` (fijada antes de ver resultados), apoyada por *accuracy* y matriz de confusión.  
- **Umbral de éxito:** `F1_macro > 0.80` (superando en al menos \+15 puntos porcentuales al baseline) y tasa de error `< 10 %` en el subconjunto marcado como fiable tras aplicar el filtro de incertidumbre (`probabilidad fuera de [0.35, 0.65]`, `contraste >= 0.10` y `0.20 <= brillo <= 0.85`).  
- **Baseline previsto:** `DummyClassifier(strategy="most_frequent")` y regla base sobre descriptores de imagen (`02_baseline.ipynb`), con partición estratificada y `SEMILLA = 42`.  
- &nbsp;

## 6\. Modelos previstos

- Baseline simple (`DummyClassifier`), modelo base de color/contraste y red neuronal (`CNN` / transferencia de aprendizaje en S15) adaptada a hojas de papa con criterio explícito de cuándo no fiarse.

## 7\. Demostrador previsto

- **Tecnología:** aplicación sencilla en Python/Colab/interfaz ligera para subir una foto de hoja de papa, ver `sana` o `enferma` y mostrar un aviso claro de «no fiarse / revisar» si la confianza o el contraste son bajos.

## 8\. Riesgos y mitigación

- **No distingue si la imagen no es de patata:** Al ser un clasificador binario (`sana`/`enferma`), responderá igualmente ante otra planta. *Mitigación:* probar con 5–10 imágenes de otras plantas en S16, documentar el comportamiento y mostrar aviso obligatorio en la demo que solo vale para patatas..  
- **Baja calidad visual o niebla/sombra en parcela:** comprobar contraste/confianza y activar `no_fiarse` para revisión humana.  
- **Diferencia entre imágenes de referencia y variedades de papa o  patata:** documentar el límite de dominio y validar con muestras de otras clases de papa o patata.  
- **Desequilibrio entre clases:** revisar en el EDA, usar estratificación y evaluar con `F1_macro`.  
- **Clasificación preliminar AI Act / RGPD:** sin datos personales de personas; sistema de apoyo con supervisión humana ante dudas y transparencia sobre sus límites.

## 9\. Backlog y objetivos por sprint

- **Sprint 14:** cerrar ficha de patatas, plan de datos y licencias (`PlantVillage-Dataset`), `01_eda.ipynb`, `02_baseline.ipynb`, backlog, plan ético y repositorio.  
- **Sprint 15:** entrenar y comparar al menos 3 modelos (incluida red neuronal) y registrar experimentos.  
- **Sprint 16:** evaluación con gráficos, análisis de cuándo no fiarnos, demostrador y memoria técnica.  
- **Sprint 17:** presentación (≤ 12 diapositivas), ensayo y defensa oral de todo el equipo.

&nbsp;
