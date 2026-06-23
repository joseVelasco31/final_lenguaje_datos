#INICIO
from models.persona import Persona

class Miembro(Persona):
    
    def __init__(self, id_persona, nombre, email, fecha_ingreso, estado, departamento):
        super().__init__(id_persona, nombre, email, fecha_ingreso, estado)
        self.departamento = departamento
    
    #PROCESO
    def get_departamento(self):
        """Obtiene el departamento del miembro"""
        return self.departamento
    
    def set_departamento(self, departamento):
        """Modifica el departamento del miembro"""
        self.departamento = departamento
    
    #SALIDA
    def __str__(self):
        """Representacion en texto del miembro"""
        return f"ID: {self.id_persona} | {self.nombre} | {self.email} | Depto: {self.departamento} | Estado: {self.estado}"
    
    def __repr__(self):
        """Representacion tecnica"""
        return f"Miembro({self.id_persona}, {self.nombre}, {self.departamento})"
