#INICIO
"""
Modulo de clasificacion automatica con modelos preentrenados de Hugging Face
- Categoria: zero-shot-classification con MoritzLaurer/mDeBERTa-v3-base-mnli-xnli
- Prioridad: analisis de emocion con pysentimiento/robertuito-emotion-analysis
"""
import os
os.environ["HF_HUB_DISABLE_PROGRESS_BARS"] = "1"
os.environ["TRANSFORMERS_VERBOSITY"] = "error"

import warnings
warnings.filterwarnings("ignore")

import logging
logging.getLogger("huggingface_hub").setLevel(logging.ERROR)

from transformers import pipeline
from transformers.utils import logging as hf_logging
hf_logging.set_verbosity_error()

# Etiquetas en español para el modelo de categoria (zero-shot)
# Mientras mas especificas y con palabras clave reales, mejor detecta el modelo
CATEGORIAS_LABELS = {
    1: "problema de hardware: teclado, mouse, monitor, pantalla, impresora, laptop que no prende o no enciende, equipo fisico dañado, mi pantalla esta rota",
    2: "problema de software: programas, aplicaciones, Windows o sistema operativo que falla",
    3: "problema de red: internet, wifi, conexion lenta o VPN",
    4: "problema de cuenta: contrasena, acceso, inicio de sesion o credenciales",
    5: "otro tipo de problema no relacionado a los anteriores"
}

# Mapeo de la emocion detectada hacia la prioridad del ticket
EMOCION_A_PRIORIDAD = {
    'anger': 3, 'fear': 3,           # ALTA - tono urgente/critico
    'sadness': 2, 'disgust': 2, 'others': 2,    # MEDIA
    'joy': 1, 'surprise': 1                     # BAJA
}


class ClasificadorML:
    """Clasificador de tickets usando modelos preentrenados de Hugging Face"""

    def __init__(self):
        self.modelo_categoria = None
        self.modelo_prioridad = None

    #PROCESO
    def cargar_modelo_categoria(self):
        """Carga el modelo zero-shot para categoria (la primera vez descarga el modelo)"""
        if self.modelo_categoria is None:
            self.modelo_categoria = pipeline(
                "zero-shot-classification",
                model="MoritzLaurer/mDeBERTa-v3-base-mnli-xnli"
            )

    def cargar_modelo_prioridad(self):
        """Carga el modelo de emociones para prioridad (la primera vez descarga el modelo)"""
        if self.modelo_prioridad is None:
            self.modelo_prioridad = pipeline(
                "text-classification",
                model="pysentimiento/robertuito-emotion-analysis"
            )

    def clasificar_categoria(self, texto):
        """Predice la categoria del ticket. Retorna (id_categoria, confianza)"""
        self.cargar_modelo_categoria()
        etiquetas = list(CATEGORIAS_LABELS.values())
        resultado = self.modelo_categoria(
            texto,
            candidate_labels=etiquetas,
            hypothesis_template="Este ticket trata sobre un {}."
        )
        mejor_etiqueta = resultado['labels'][0]
        confianza = resultado['scores'][0]

        for id_categoria, etiqueta in CATEGORIAS_LABELS.items():
            if etiqueta == mejor_etiqueta:
                return id_categoria, confianza
        return 5, confianza  # fallback: OTROS

    def clasificar_prioridad(self, texto):
        """Predice la prioridad del ticket segun la emocion detectada. Retorna (id_prioridad, confianza)"""
        self.cargar_modelo_prioridad()
        resultado = self.modelo_prioridad(texto)[0]
        emocion = resultado['label'].lower()
        confianza = resultado['score']
        
        if confianza < 0.5:
            # Poca confianza en la emocion detectada: MEDIA es la opcion mas segura
            return 2, confianza
        
        id_prioridad = EMOCION_A_PRIORIDAD.get(emocion, 2)  # fallback: MEDIA
        return id_prioridad, confianza

    #SALIDA
    def __str__(self):
        """Representacion en texto"""
        cat = "Cargado" if self.modelo_categoria else "No cargado"
        prio = "Cargado" if self.modelo_prioridad else "No cargado"
        return f"ClasificadorML (categoria: {cat}, prioridad: {prio})"
