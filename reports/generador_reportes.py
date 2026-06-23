#INICIO
import csv
from functools import reduce

class GeneradorReportes:
    """Genera reportes y estadisticas de tickets, y permite exportarlos a CSV"""
    
    def __init__(self, nombres_categoria, nombres_prioridad, nombres_miembro):
        self.nombres_categoria = nombres_categoria
        self.nombres_prioridad = nombres_prioridad
        self.nombres_miembro = nombres_miembro
    
    #PROCESO
    def generar_resumen(self, tickets):
        """Calcula las estadisticas generales a partir de la lista de tickets"""
        total = len(tickets)
        abiertos = len(list(filter(lambda t: t['estado'] == 'abierto', tickets)))
        cerrados = len(list(filter(lambda t: t['estado'] == 'cerrado', tickets)))
        
        por_categoria = {}
        por_prioridad = {}
        por_miembro = {}
        
        for ticket in tickets:
            categoria = self.nombres_categoria.get(ticket['id_categoria'], 'DESCONOCIDO')
            por_categoria[categoria] = por_categoria.get(categoria, 0) + 1
            
            prioridad = self.nombres_prioridad.get(ticket['id_prioridad'], 'DESCONOCIDO')
            por_prioridad[prioridad] = por_prioridad.get(prioridad, 0) + 1
            
            miembro = self.nombres_miembro.get(ticket['id_miembro_asignado'], 'DESCONOCIDO')
            por_miembro[miembro] = por_miembro.get(miembro, 0) + 1
        
        return {
            'total': total,
            'abiertos': abiertos,
            'cerrados': cerrados,
            'por_categoria': por_categoria,
            'por_prioridad': por_prioridad,
            'por_miembro': por_miembro,
            'tiempo_promedio_horas': self.tiempo_promedio_resolucion(tickets)
        }
    
    def tiempo_promedio_resolucion(self, tickets):
        """Calcula el tiempo promedio de resolucion (en horas) de los tickets cerrados,
        usando funciones de orden superior: filter, map y reduce"""
        cerrados_con_fechas = list(filter(
            lambda t: t['estado'] == 'cerrado' and t['fecha_cierre'] and t['fecha_creacion'],
            tickets
        ))
        
        if not cerrados_con_fechas:
            return 0
        
        diferencias_horas = list(map(
            lambda t: (t['fecha_cierre'] - t['fecha_creacion']).total_seconds() / 3600,
            cerrados_con_fechas
        ))
        
        suma_horas = reduce(lambda acumulado, horas: acumulado + horas, diferencias_horas)
        return suma_horas / len(diferencias_horas)
    
    def exportar_csv(self, tickets, ruta_archivo):
        """Exporta la lista completa de tickets a un archivo CSV, agregando columnas con nombres legibles"""
        if not tickets:
            return False
        
        filas = []
        for ticket in tickets:
            fila = dict(ticket)  # copia, no modifica el ticket original
            fila['categoria'] = self.nombres_categoria.get(ticket['id_categoria'], 'DESCONOCIDO')
            fila['prioridad'] = self.nombres_prioridad.get(ticket['id_prioridad'], 'DESCONOCIDO')
            fila['miembro_asignado'] = self.nombres_miembro.get(ticket['id_miembro_asignado'], 'DESCONOCIDO')
            filas.append(fila)
        
        columnas = list(filas[0].keys())
        
        # Punto y coma como delimitador: Excel en espanol lo separa en columnas automaticamente
        with open(ruta_archivo, 'w', newline='', encoding='utf-8') as archivo:
            escritor = csv.DictWriter(archivo, fieldnames=columnas, delimiter=';')
            escritor.writeheader()
            escritor.writerows(filas)
        
        return True
    
    #SALIDA
    def __str__(self):
        """Representacion en texto"""
        return "GeneradorReportes - Estadisticas y exportacion CSV"
