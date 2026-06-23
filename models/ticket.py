#INICIO
from datetime import datetime

class Ticket:
    """Clase Ticket - Representa un ticket de soporte tecnico"""
    
    def __init__(self, id_ticket, titulo, descripcion, estado, fecha_creacion, id_miembro_asignado, id_categoria, id_prioridad,
                 fecha_cierre=None, nombre_cliente=None, telefono_cliente=None, area_cliente=None, detalle_solucion=None):
        self.id_ticket = id_ticket
        self.titulo = titulo
        self.descripcion = descripcion
        self.estado = estado
        self.fecha_creacion = fecha_creacion
        self.fecha_cierre = fecha_cierre
        self.id_miembro_asignado = id_miembro_asignado
        self.id_categoria = id_categoria
        self.id_prioridad = id_prioridad
        self.nombre_cliente = nombre_cliente
        self.telefono_cliente = telefono_cliente
        self.area_cliente = area_cliente
        self.detalle_solucion = detalle_solucion
    
    #PROCESO
    def get_id(self):
        """Obtiene el ID del ticket"""
        return self.id_ticket
    
    def get_titulo(self):
        """Obtiene el titulo del ticket"""
        return self.titulo
    
    def set_titulo(self, titulo):
        """Modifica el titulo"""
        self.titulo = titulo
    
    def get_descripcion(self):
        """Obtiene la descripcion"""
        return self.descripcion
    
    def set_descripcion(self, descripcion):
        """Modifica la descripcion"""
        self.descripcion = descripcion
    
    def get_estado(self):
        """Obtiene el estado (abierto/cerrado)"""
        return self.estado
    
    def set_estado(self, estado):
        """Modifica el estado"""
        if estado in ['abierto', 'cerrado']:
            self.estado = estado
            return True
        return False
    
    def get_miembro_asignado(self):
        """Obtiene el ID del miembro asignado"""
        return self.id_miembro_asignado
    
    def set_miembro_asignado(self, id_miembro):
        """Asigna un miembro al ticket"""
        self.id_miembro_asignado = id_miembro
    
    def get_categoria(self):
        """Obtiene la categoria del ticket"""
        return self.id_categoria
    
    def get_prioridad(self):
        """Obtiene la prioridad del ticket"""
        return self.id_prioridad
    
    def get_fecha_creacion(self):
        """Obtiene la fecha de creacion"""
        return self.fecha_creacion
    
    def get_fecha_cierre(self):
        """Obtiene la fecha de cierre"""
        return self.fecha_cierre
    
    def get_nombre_cliente(self):
        """Obtiene el nombre del cliente"""
        return self.nombre_cliente
    
    def get_telefono_cliente(self):
        """Obtiene el telefono del cliente"""
        return self.telefono_cliente
    
    def get_area_cliente(self):
        """Obtiene el area desde donde se comunica el cliente"""
        return self.area_cliente
    
    def es_gerencia(self):
        """Indica si el cliente se comunica desde Gerencia"""
        return 'gerencia' in self.area_cliente.lower() if self.area_cliente else False
    
    def get_detalle_solucion(self):
        """Obtiene el detalle de la solucion del ticket"""
        return self.detalle_solucion
    
    def cerrar_ticket(self, detalle_solucion=None, fecha_cierre=None):
        """Cierra el ticket y guarda el detalle de la solucion"""
        self.estado = 'cerrado'
        self.detalle_solucion = detalle_solucion
        self.fecha_cierre = fecha_cierre if fecha_cierre else datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    #SALIDA
    def __str__(self):
        """Representacion en texto del ticket"""
        return f"[{self.id_ticket}] {self.titulo} | Estado: {self.estado} | Prioridad: {self.id_prioridad}"
    
    def __repr__(self):
        """Representacion tecnica"""
        return f"Ticket({self.id_ticket}, {self.titulo}, {self.estado})"
