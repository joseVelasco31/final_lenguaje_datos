#INICIO
from ml.clasificador_ml import ClasificadorML

# Asignacion automatica de miembro segun la categoria detectada
# (departamento responsable de cada tipo de problema)
CATEGORIA_A_MIEMBRO = {
    1: 1,  # HARDWARE -> Jose Velasco (Soporte Tecnico)
    2: 1,  # SOFTWARE -> Jose Velasco (Soporte Tecnico)
    3: 2,  # RED -> Astrid Palomino (Infraestructura)
    4: 3,  # CUENTAS -> Roosevelt Orbegozo (Seguridad Informatica)
    5: 4   # OTROS -> David Condori (Mantenimiento)
}


class Clasificador:
    """Clase Clasificador - Clasificacion automatica de tickets con Hugging Face"""
    
    def __init__(self):
        self.modelo = ClasificadorML()
    
    #PROCESO
    def cargar_modelos(self):
        """Carga los modelos de Hugging Face"""
        self.modelo.cargar_modelo_categoria()
        self.modelo.cargar_modelo_prioridad()
    
    def clasificar_ticket(self, titulo, descripcion):
        """Clasifica un ticket completo: categoria, prioridad y miembro asignado"""
        texto = f"{titulo}. {descripcion}"
        id_categoria, confianza_categoria = self.obtener_categoria(texto)
        id_prioridad, confianza_prioridad = self.obtener_prioridad(texto)
        id_miembro = self.asignar_miembro(id_categoria)
        
        return {
            'id_categoria': id_categoria,
            'id_prioridad': id_prioridad,
            'id_miembro': id_miembro,
            'confianza_categoria': confianza_categoria,
            'confianza_prioridad': confianza_prioridad
        }
    
    def obtener_categoria(self, texto):
        """Predice la categoria del ticket"""
        return self.modelo.clasificar_categoria(texto)
    
    def obtener_prioridad(self, texto):
        """Predice la prioridad del ticket"""
        return self.modelo.clasificar_prioridad(texto)
    
    def asignar_miembro(self, id_categoria):
        """Asigna automaticamente el miembro responsable segun la categoria"""
        return CATEGORIA_A_MIEMBRO.get(id_categoria, 1)
    
    #SALIDA
    def __str__(self):
        """Representacion en texto"""
        return f"Clasificador de Tickets ({self.modelo})"
