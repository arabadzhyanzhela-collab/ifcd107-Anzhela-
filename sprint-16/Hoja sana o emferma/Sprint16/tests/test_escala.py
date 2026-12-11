import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "demostrador")))
import logica

# Medidas reales (escala 0-255) de dos fotos de PlantVillage: Potato___healthy y Potato___Early_blight
SANA = {"ancho": 256, "alto": 256, "brillo": 113.81, "contraste": 49.96, "verdor": 7.74}
ENFERMA = {"ancho": 256, "alto": 256, "brillo": 112.92, "contraste": 52.8, "verdor": 2.46}


def test_dos_hojas_reales_opuestas_no_dan_lo_mismo():
    modelo, meta = logica.cargar_modelo()
    p_sana = logica.predecir_hoja(SANA, modelo, meta)["probabilidad"]
    p_enferma = logica.predecir_hoja(ENFERMA, modelo, meta)["probabilidad"]
    assert p_enferma - p_sana > 0.3, f"sana={p_sana} enferma={p_enferma}: el modelo no las separa"


def test_la_probabilidad_cambia_con_el_brillo():
    modelo, meta = logica.cargar_modelo()
    ps = {logica.predecir_hoja({**SANA, "brillo": b}, modelo, meta)["probabilidad"] for b in (60, 90, 120, 150, 180, 210)}
    assert len(ps) > 1, "el modelo ignora el brillo: ¿escala de entrenamiento distinta?"
