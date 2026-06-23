#INICIO
from datetime import datetime

class Persona:
    
    def __init__(self, id_persona, nombre, email, fecha_ingreso, estado):
        self.id_persona = id_persona
        self.nombre = nombre
        self.email = email
        self.fecha_ingreso = fecha_ingreso
        self.estado = estado
    
    #PROCESO
    def get_id(self):
        """Obtiene el ID de la persona"""
        return self.id_persona
    
    def get_nombre(self):
        """Obtiene el nombre de la persona"""
        return self.nombre
    
    def set_nombre(self, nombre):
        """Modifica el nombre de la persona"""
        self.nombre = nombre
    
    def get_email(self):
        """Obtiene el email de la persona"""
        return self.email
    
    def set_email(self, email):
        """Modifica el email de la persona"""
        if self.validar_email(email):
            self.email = email
            return True
        return False
    
    def get_fecha_ingreso(self):
        """Obtiene la fecha de ingreso"""
        return self.fecha_ingreso
    
    def get_estado(self):
        """Obtiene el estado de la persona"""
        return self.estado
    
    def set_estado(self, estado):
        """Modifica el estado de la persona"""
        if estado in ['activo', 'inactivo']:
            self.estado = estado
            return True
        return False
    
    def validar_email(self, email):
        """Valida el formato del email"""
        return '@' in email and '.' in email.split('@')[1]
    
    #SALIDA
    def __str__(self):
        """Representacion en texto de la persona"""
        return f"ID: {self.id_persona} | {self.nombre} | {self.email} | Estado: {self.estado}"
    
    def __repr__(self):
        """Representacion tecnica"""
        return f"Persona({self.id_persona}, {self.nombre}, {self.email}, {self.estado})"
