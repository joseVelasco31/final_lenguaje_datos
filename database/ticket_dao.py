#INICIO
from config.conexion import Conexion
from models.ticket import Ticket

class TicketDAO:
    """Clase TicketDAO - CRUD de Tickets con MySQL"""
    
    def __init__(self):
        self.conexion = Conexion()
        self.conexion.conectar()
    
    #PROCESO - CREATE
    def crear_ticket(self, titulo, descripcion, nombre_cliente, telefono_cliente, area_cliente, id_miembro, id_categoria, id_prioridad):
        """Crea un nuevo ticket en la base de datos"""
        consulta = """
        INSERT INTO tickets (titulo, descripcion, nombre_cliente, telefono_cliente, area_cliente, estado, fecha_creacion, id_miembro_asignado, id_categoria, id_prioridad)
        VALUES (%s, %s, %s, %s, %s, %s, NOW(), %s, %s, %s)
        """
        parametros = (titulo, descripcion, nombre_cliente, telefono_cliente, area_cliente, 'abierto', id_miembro, id_categoria, id_prioridad)
        
        if self.conexion.ejecutar_consulta(consulta, parametros):
            return self.conexion.obtener_cursor().lastrowid
        return None
    
    #PROCESO - READ
    def obtener_todos_tickets(self):
        """Obtiene todos los tickets"""
        consulta = "SELECT * FROM tickets"
        resultados = self.conexion.obtener_resultados(consulta)
        return resultados if resultados else []
    
    def obtener_ticket_por_id(self, id_ticket):
        """Obtiene un ticket especifico por ID"""
        consulta = "SELECT * FROM tickets WHERE id_ticket = %s"
        resultados = self.conexion.obtener_resultados(consulta, (id_ticket,))
        return resultados[0] if resultados else None
    
    def obtener_tickets_por_miembro(self, id_miembro):
        """Obtiene todos los tickets de un miembro"""
        consulta = "SELECT * FROM tickets WHERE id_miembro_asignado = %s"
        resultados = self.conexion.obtener_resultados(consulta, (id_miembro,))
        return resultados if resultados else []
    
    def obtener_tickets_abiertos(self):
        """Obtiene todos los tickets abiertos"""
        consulta = "SELECT * FROM tickets WHERE estado = 'abierto'"
        resultados = self.conexion.obtener_resultados(consulta)
        return resultados if resultados else []
    
    def obtener_tickets_cerrados(self):
        """Obtiene todos los tickets cerrados"""
        consulta = "SELECT * FROM tickets WHERE estado = 'cerrado'"
        resultados = self.conexion.obtener_resultados(consulta)
        return resultados if resultados else []
    
    #PROCESO - UPDATE
    def actualizar_ticket(self, id_ticket, titulo=None, descripcion=None, estado=None, id_miembro=None):
        """Actualiza un ticket existente"""
        campos = []
        parametros = []
        
        if titulo:
            campos.append("titulo = %s")
            parametros.append(titulo)
        if descripcion:
            campos.append("descripcion = %s")
            parametros.append(descripcion)
        if estado:
            campos.append("estado = %s")
            parametros.append(estado)
        if id_miembro:
            campos.append("id_miembro_asignado = %s")
            parametros.append(id_miembro)
        
        if not campos:
            print("❌ No hay campos para actualizar")
            return False
        
        parametros.append(id_ticket)
        consulta = f"UPDATE tickets SET {', '.join(campos)} WHERE id_ticket = %s"
        
        if self.conexion.ejecutar_consulta(consulta, parametros):
            print(f"✅ Ticket {id_ticket} actualizado")
            return True
        return False
    
    def cerrar_ticket(self, id_ticket, detalle_solucion=None):
        """Cierra un ticket y guarda el detalle de la solucion"""
        consulta = "UPDATE tickets SET estado = 'cerrado', fecha_cierre = NOW(), detalle_solucion = %s WHERE id_ticket = %s"
        return self.conexion.ejecutar_consulta(consulta, (detalle_solucion, id_ticket))
    
    def reasignar_ticket(self, id_ticket, nuevo_id_miembro, nueva_categoria=None):
        """Cambia el miembro responsable de un ticket, y opcionalmente su categoria. El ticket sigue abierto."""
        if nueva_categoria:
            consulta = "UPDATE tickets SET id_miembro_asignado = %s, id_categoria = %s WHERE id_ticket = %s"
            return self.conexion.ejecutar_consulta(consulta, (nuevo_id_miembro, nueva_categoria, id_ticket))
        consulta = "UPDATE tickets SET id_miembro_asignado = %s WHERE id_ticket = %s"
        return self.conexion.ejecutar_consulta(consulta, (nuevo_id_miembro, id_ticket))
    
    #PROCESO - DELETE
    def eliminar_ticket(self, id_ticket):
        """Elimina permanentemente un ticket y sus resultados de clasificacion asociados"""
        self.conexion.ejecutar_consulta("DELETE FROM resultados_clasificacion WHERE id_ticket = %s", (id_ticket,))
        return self.conexion.ejecutar_consulta("DELETE FROM tickets WHERE id_ticket = %s", (id_ticket,))
    
    #PROCESO - RESULTADOS DE CLASIFICACION (IA)
    def guardar_resultado_clasificacion(self, id_ticket, categoria_predicha, prioridad_predicha, confianza_categoria, confianza_prioridad):
        """Guarda el resultado original del modelo de IA (antes de cualquier ajuste de reglas de negocio)"""
        consulta = """
        INSERT INTO resultados_clasificacion (id_ticket, categoria_predicha, prioridad_predicha, confianza_categoria, confianza_prioridad, fecha_clasificacion)
        VALUES (%s, %s, %s, %s, %s, NOW())
        """
        parametros = (id_ticket, categoria_predicha, prioridad_predicha, confianza_categoria, confianza_prioridad)
        return self.conexion.ejecutar_consulta(consulta, parametros)
    
    #SALIDA
    def __str__(self):
        """Representacion en texto"""
        return "TicketDAO - CRUD de Tickets con MySQL"
    
    def __del__(self):
        """Destructor - Cierra conexion"""
        if self.conexion:
            self.conexion.desconectar()
