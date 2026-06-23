#INICIO
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from models.miembro import Miembro
from models.ticket import Ticket
from models.clasificador import Clasificador
from database.ticket_dao import TicketDAO
from database.logger import escribir_log
from reports.generador_reportes import GeneradorReportes

NOMBRES_CATEGORIA = {1: 'HARDWARE', 2: 'SOFTWARE', 3: 'RED', 4: 'CUENTAS', 5: 'OTROS'}
NOMBRES_PRIORIDAD = {1: 'BAJA', 2: 'MEDIA', 3: 'ALTA'}

def formatear_id_ticket(id_ticket):
    """Da formato TK-00000 al ID del ticket"""
    return f"TK-{id_ticket:05d}"

def solo_letras(texto):
    """Verifica que el texto contenga solo letras y espacios (sin numeros)"""
    return texto.replace(' ', '').isalpha()

def es_telefono_valido(texto):
    """Verifica que el telefono tenga exactamente 9 numeros, sin letras"""
    return texto.isdigit() and len(texto) == 9

def contiene_letras(texto):
    """Verifica que el texto no sea solo numeros (debe tener al menos una letra)"""
    return any(caracter.isalpha() for caracter in texto)

def capitalizar_nombre(texto):
    """Pone en mayuscula la primera letra de cada palabra (para nombres de personas)"""
    return ' '.join(palabra.capitalize() for palabra in texto.split())

def capitalizar_frase(texto):
    """Pone en mayuscula solo la primera letra del texto, sin tocar el resto"""
    return texto[0].upper() + texto[1:] if texto else texto

class AppMain:
    """Clase AppMain - Menu principal de la aplicacion"""
    
    def __init__(self):
        self.ticket_dao = TicketDAO()
        self.clasificador = Clasificador()
        self.miembros = {}
        self.cargar_miembros()
        self.generador_reportes = GeneradorReportes(
            NOMBRES_CATEGORIA, NOMBRES_PRIORIDAD,
            {id_m: m.get_nombre() for id_m, m in self.miembros.items()}
        )
    
    def cargar_miembros(self):
        """Carga los miembros de la base de datos"""
        # Miembros hardcodeados para ahora (Semana 3)
        self.miembros = {
            1: Miembro(1, 'Jose Velasco Barrientos', 'jvelasco@canvia.com', '2026-01-15', 'activo', 'Soporte Tecnico'),
            2: Miembro(2, 'Astrid Palomino Pozo', 'apalomino@canvia.com', '2026-01-20', 'activo', 'Infraestructura'),
            3: Miembro(3, 'Roosevelt Orbegozo Dancourt', 'rorbegozo@canvia.com', '2026-02-01', 'activo', 'Seguridad Informatica'),
            4: Miembro(4, 'David Condori Calizaya', 'dcondori@canvia.com', '2026-02-10', 'activo', 'Mantenimiento')
        }
        print("✅ Miembros cargados")
    
    #PROCESO
    def menu_principal(self):
        """Muestra el menu principal"""
        while True:
            print("\n" + "="*60)
            print("SISTEMA DE CLASIFICACION DE TICKETS TI")
            print("="*60)
            print("1. Ver todos los tickets")
            print("2. Ver tickets abiertos")
            print("3. Ver tickets cerrados")
            print("4. Crear nuevo ticket")
            print("5. Ver tickets por miembro")
            print("6. Cerrar un ticket")
            print("7. Reasignar un ticket")
            print("8. Eliminar un ticket")
            print("9. Buscar ticket por numero")
            print("10. Ver reportes y estadisticas")
            print("11. Salir")
            print("="*60)
            
            opcion = input("Selecciona una opcion (1-11): ").strip()
            
            try:
                if opcion == '1':
                    self.ver_todos_tickets()
                    self.continuar_o_salir(self.ver_todos_tickets)
                elif opcion == '2':
                    self.ver_tickets_abiertos()
                    self.continuar_o_salir(self.ver_tickets_abiertos)
                elif opcion == '3':
                    self.ver_tickets_cerrados()
                    self.continuar_o_salir(self.ver_tickets_cerrados)
                elif opcion == '4':
                    self.crear_ticket()
                    self.continuar_o_salir(self.crear_ticket)
                elif opcion == '5':
                    self.ver_tickets_miembro()
                    self.continuar_o_salir(self.ver_tickets_miembro)
                elif opcion == '6':
                    self.cerrar_ticket()
                    self.continuar_o_salir(self.cerrar_ticket)
                elif opcion == '7':
                    self.reasignar_ticket()
                    self.continuar_o_salir(self.reasignar_ticket)
                elif opcion == '8':
                    self.eliminar_ticket()
                    self.continuar_o_salir(self.eliminar_ticket)
                elif opcion == '9':
                    self.buscar_ticket()
                    self.continuar_o_salir(self.buscar_ticket)
                elif opcion == '10':
                    self.ver_reportes()
                    self.continuar_o_salir(self.ver_reportes)
                elif opcion == '11':
                    print("✅ Programa finalizado")
                    break
                else:
                    print("❌ Opcion no valida")
            except SystemExit:
                raise
            except Exception as e:
                print(f"❌ Ocurrio un error inesperado: {e}")
                escribir_log(f"ERROR inesperado en el menu: {e}")
    
    def continuar_o_salir(self, accion):
        """Submenu que aparece despues de cada accion: volver, repetir o salir"""
        while True:
            print("\n" + "-"*60)
            print("1. Volver al menu principal")
            print("2. Repetir esta accion")
            print("3. Salir del programa")
            print("-"*60)
            opcion = input("Selecciona una opcion (1-3): ").strip()
            
            if opcion == '1':
                return
            elif opcion == '2':
                accion()
            elif opcion == '3':
                print("✅ Programa finalizado")
                sys.exit(0)
            else:
                print("❌ Opcion no valida")
    
    def ver_todos_tickets(self):
        """Muestra todos los tickets"""
        tickets = self.ticket_dao.obtener_todos_tickets()
        if tickets:
            self.mostrar_tickets_paginado(tickets)
        else:
            print("❌ No hay tickets")
    
    def ver_tickets_abiertos(self):
        """Muestra tickets abiertos"""
        tickets = self.ticket_dao.obtener_tickets_abiertos()
        if tickets:
            self.mostrar_tickets_paginado(tickets, mostrar_miembro=True)
        else:
            print("✅ No hay tickets abiertos")
    
    def ver_tickets_cerrados(self):
        """Muestra tickets cerrados"""
        tickets = self.ticket_dao.obtener_tickets_cerrados()
        if tickets:
            self.mostrar_tickets_paginado(tickets, mostrar_cierre=True)
        else:
            print("❌ No hay tickets cerrados")
    
    def crear_ticket(self):
        """Crea un nuevo ticket con clasificacion automatica (categoria, prioridad y miembro)"""
        print("\n--- CREAR NUEVO TICKET ---")
        
        nombre_cliente = input("Nombre del cliente: ").strip()
        while not solo_letras(nombre_cliente):
            print("❌ El nombre solo debe contener letras")
            nombre_cliente = input("Nombre del cliente: ").strip()
        nombre_cliente = capitalizar_nombre(nombre_cliente)
        
        telefono_cliente = input("Telefono del cliente: ").strip()
        while not es_telefono_valido(telefono_cliente):
            print("❌ El telefono debe tener exactamente 9 numeros, sin letras")
            telefono_cliente = input("Telefono del cliente: ").strip()
        
        area_cliente = input("Area desde donde se comunica: ").strip()
        while not contiene_letras(area_cliente):
            print("❌ El area no puede estar vacia ni ser solo numeros")
            area_cliente = input("Area desde donde se comunica: ").strip()
        area_cliente = capitalizar_frase(area_cliente)
        
        titulo = input("Titulo del ticket: ").strip()
        while not contiene_letras(titulo):
            print("❌ El titulo no puede estar vacio ni ser solo numeros")
            titulo = input("Titulo del ticket: ").strip()
        titulo = capitalizar_frase(titulo)
        
        descripcion = input("Descripcion: ").strip()
        while not contiene_letras(descripcion):
            print("❌ La descripcion no puede estar vacia ni ser solo numeros")
            descripcion = input("Descripcion: ").strip()
        descripcion = capitalizar_frase(descripcion)
        
        texto = f"{titulo}. {descripcion}"
        
        print()
        self.mostrar_barra_progreso(0)
        id_categoria, confianza_categoria = self.clasificador.obtener_categoria(texto)
        self.mostrar_barra_progreso(50)
        id_prioridad, confianza_prioridad = self.clasificador.obtener_prioridad(texto)
        id_miembro = self.clasificador.asignar_miembro(id_categoria)
        self.mostrar_barra_progreso(100)
        print()
        
        print(f"📁 Categoria detectada: {NOMBRES_CATEGORIA[id_categoria]} ({confianza_categoria*100:.1f}% confianza)")
        
        id_prioridad_predicha = id_prioridad  # lo que dijo el modelo, antes de cualquier ajuste
        es_gerencia = 'gerencia' in area_cliente.lower()
        if es_gerencia and id_prioridad != 3:
            print(f"⚠️  Prioridad detectada: {NOMBRES_PRIORIDAD[id_prioridad]} ({confianza_prioridad*100:.1f}% confianza) → ALTA (cliente de Gerencia)")
            id_prioridad = 3
        else:
            print(f"⚠️  Prioridad detectada: {NOMBRES_PRIORIDAD[id_prioridad]} ({confianza_prioridad*100:.1f}% confianza)")
        
        print(f"👤 Asignado automaticamente a: {self.miembros[id_miembro].get_nombre()}")
        
        nuevo_id = self.ticket_dao.crear_ticket(titulo, descripcion, nombre_cliente, telefono_cliente, area_cliente, id_miembro, id_categoria, id_prioridad)
        if nuevo_id:
            print(f"✅ Ticket {formatear_id_ticket(nuevo_id)} creado exitosamente")
            escribir_log(f"Ticket {formatear_id_ticket(nuevo_id)} creado | categoria={NOMBRES_CATEGORIA[id_categoria]} | "
                         f"prioridad={NOMBRES_PRIORIDAD[id_prioridad]} | miembro={self.miembros[id_miembro].get_nombre()}")
            
            self.ticket_dao.guardar_resultado_clasificacion(
                nuevo_id,
                NOMBRES_CATEGORIA[id_categoria],
                NOMBRES_PRIORIDAD[id_prioridad_predicha],
                round(confianza_categoria, 4),
                round(confianza_prioridad, 4)
            )
        else:
            print("❌ Error al crear ticket")
            escribir_log(f"ERROR: no se pudo crear el ticket '{titulo}'")
    
    def mostrar_barra_progreso(self, porcentaje, ancho=20):
        """Muestra una barra de progreso en la misma linea de la consola"""
        completado = int(ancho * porcentaje / 100)
        barra = "█" * completado + "░" * (ancho - completado)
        sys.stdout.write(f"\r🤖 Clasificando... [{barra}] {porcentaje}%")
        sys.stdout.flush()
    
    def ver_tickets_miembro(self):
        """Muestra tickets de un miembro"""
        print("\nMiembros disponibles:")
        for id_m, m in self.miembros.items():
            print(f"  {id_m}. {m.get_nombre()}")
        
        try:
            id_miembro = int(input("Selecciona miembro (1-4): "))
        except ValueError:
            print("❌ Debes ingresar un numero valido")
            return
        
        if id_miembro in self.miembros:
            tickets = self.ticket_dao.obtener_tickets_por_miembro(id_miembro)
            if tickets:
                print(f"\n📋 Tickets de {self.miembros[id_miembro].get_nombre()}:")
                self.mostrar_tickets_paginado(tickets)
            else:
                print("❌ Sin tickets asignados")
        else:
            print("❌ Miembro no encontrado")
    
    def mostrar_tickets_paginado(self, tickets, mostrar_miembro=False, mostrar_cierre=False):
        """Muestra una lista de tickets de 10 en 10, preguntando si se quiere ver mas"""
        total = len(tickets)
        print(f"\n📋 Total: {total}\n")
        
        tamano_pagina = 10
        inicio = 0
        
        while inicio < total:
            fin = min(inicio + tamano_pagina, total)
            for ticket in tickets[inicio:fin]:
                linea = f"[{formatear_id_ticket(ticket['id_ticket'])}] {ticket['titulo']} | Estado: {ticket['estado']}"
                if mostrar_miembro:
                    linea += f" | Miembro: {ticket['id_miembro_asignado']}"
                if mostrar_cierre:
                    linea += f" | Cerrado: {ticket['fecha_cierre']}"
                if not mostrar_cierre:
                    linea += f" | Prioridad: {ticket['id_prioridad']}"
                print(linea)
            
            inicio = fin
            restantes = total - inicio
            
            if restantes > 0:
                respuesta = input(f"\n¿Ver mas? Quedan {restantes} tickets (s/n): ").strip().lower()
                if respuesta != 's':
                    break
    
    def cerrar_ticket(self):
        """Cierra un ticket y guarda el detalle de la solucion"""
        entrada = input("ID del ticket a cerrar: ").strip()
        if not entrada.isdigit():
            print("❌ Debes ingresar un numero de ticket valido")
            escribir_log(f"ERROR: intento de cerrar ticket con ID invalido '{entrada}'")
            return
        id_ticket = int(entrada)
        
        ticket = self.ticket_dao.obtener_ticket_por_id(id_ticket)
        if not ticket:
            print(f"❌ No existe el ticket {formatear_id_ticket(id_ticket)}")
            escribir_log(f"ERROR: se intento cerrar el ticket {formatear_id_ticket(id_ticket)} pero no existe")
            return
        
        if ticket['estado'] == 'cerrado':
            print(f"⚠️  El ticket {formatear_id_ticket(id_ticket)} ya estaba cerrado")
            return
        
        detalle_solucion = input("Detalle de la solucion: ").strip()
        detalle_solucion = capitalizar_frase(detalle_solucion)
        if self.ticket_dao.cerrar_ticket(id_ticket, detalle_solucion):
            print(f"✅ Ticket {formatear_id_ticket(id_ticket)} cerrado")
            escribir_log(f"Ticket {formatear_id_ticket(id_ticket)} cerrado | solucion: {detalle_solucion}")
        else:
            print("❌ Error al cerrar ticket")
            escribir_log(f"ERROR: no se pudo cerrar el ticket {formatear_id_ticket(id_ticket)}")
    
    def reasignar_ticket(self):
        """Cambia el miembro responsable de un ticket abierto, ej: la IA lo asigno mal y no es del area"""
        entrada = input("ID del ticket a reasignar: ").strip()
        if not entrada.isdigit():
            print("❌ Debes ingresar un numero de ticket valido")
            return
        id_ticket = int(entrada)
        
        ticket = self.ticket_dao.obtener_ticket_por_id(id_ticket)
        if not ticket:
            print(f"❌ No existe el ticket {formatear_id_ticket(id_ticket)}")
            return
        
        if ticket['estado'] == 'cerrado':
            print(f"⚠️  El ticket {formatear_id_ticket(id_ticket)} esta cerrado, no se puede reasignar")
            return
        
        miembro_actual = self.miembros[ticket['id_miembro_asignado']].get_nombre()
        print(f"\n[{formatear_id_ticket(id_ticket)}] {ticket['titulo']}")
        print(f"Asignado actualmente a: {miembro_actual}")
        
        print("\nMiembros disponibles:")
        for id_m, m in self.miembros.items():
            print(f"  {id_m}. {m.get_nombre()}")
        
        try:
            nuevo_id_miembro = int(input("Nuevo miembro responsable (1-4): "))
        except ValueError:
            print("❌ Debes ingresar un numero valido")
            return
        
        if nuevo_id_miembro not in self.miembros:
            print("❌ Miembro no encontrado")
            return
        
        if nuevo_id_miembro == ticket['id_miembro_asignado']:
            print("⚠️  Ya esta asignado a ese miembro")
            return
        
        categoria_actual = NOMBRES_CATEGORIA[ticket['id_categoria']]
        nueva_categoria = None
        respuesta = input(f"¿Tambien corregir la categoria? Actual: {categoria_actual} (s/n): ").strip().lower()
        if respuesta == 's':
            print("\nCategorias disponibles:")
            for id_c, nombre in NOMBRES_CATEGORIA.items():
                print(f"  {id_c}. {nombre}")
            try:
                opcion_categoria = int(input("Nueva categoria (1-5): "))
                if opcion_categoria in NOMBRES_CATEGORIA:
                    nueva_categoria = opcion_categoria
                else:
                    print("❌ Categoria no valida, se mantiene la actual")
            except ValueError:
                print("❌ Numero invalido, se mantiene la categoria actual")
        
        motivo = input("Motivo de la reasignacion: ").strip()
        motivo = capitalizar_frase(motivo)
        
        if self.ticket_dao.reasignar_ticket(id_ticket, nuevo_id_miembro, nueva_categoria):
            nuevo_miembro = self.miembros[nuevo_id_miembro].get_nombre()
            print(f"✅ Ticket {formatear_id_ticket(id_ticket)} reasignado a {nuevo_miembro}")
            mensaje_log = f"Ticket {formatear_id_ticket(id_ticket)} reasignado: {miembro_actual} -> {nuevo_miembro}"
            if nueva_categoria:
                mensaje_log += f" | categoria: {categoria_actual} -> {NOMBRES_CATEGORIA[nueva_categoria]}"
            mensaje_log += f" | motivo: {motivo}"
            escribir_log(mensaje_log)
        else:
            print("❌ Error al reasignar ticket")
            escribir_log(f"ERROR: no se pudo reasignar el ticket {formatear_id_ticket(id_ticket)}")
    
    def eliminar_ticket(self):
        """Elimina permanentemente un ticket abierto, previa confirmacion y motivo"""
        entrada = input("ID del ticket a eliminar: ").strip()
        if not entrada.isdigit():
            print("❌ Debes ingresar un numero de ticket valido")
            return
        id_ticket = int(entrada)
        
        ticket = self.ticket_dao.obtener_ticket_por_id(id_ticket)
        if not ticket:
            print(f"❌ No existe el ticket {formatear_id_ticket(id_ticket)}")
            return
        
        if ticket['estado'] == 'cerrado':
            print(f"❌ El ticket {formatear_id_ticket(id_ticket)} esta cerrado, no se puede eliminar (queda como historial)")
            return
        
        print(f"⚠️  Vas a eliminar permanentemente: [{formatear_id_ticket(id_ticket)}] {ticket['titulo']}")
        confirmacion = input("Esta accion no se puede deshacer. ¿Confirmas? (s/n): ").strip().lower()
        if confirmacion != 's':
            print("Operacion cancelada")
            return
        
        motivo = input("Motivo de la eliminacion: ").strip()
        motivo = capitalizar_frase(motivo)
        
        if self.ticket_dao.eliminar_ticket(id_ticket):
            print(f"✅ Ticket {formatear_id_ticket(id_ticket)} eliminado")
            escribir_log(f"Ticket {formatear_id_ticket(id_ticket)} eliminado permanentemente | titulo: {ticket['titulo']} | motivo: {motivo}")
        else:
            print("❌ Error al eliminar ticket")
            escribir_log(f"ERROR: no se pudo eliminar el ticket {formatear_id_ticket(id_ticket)}")
    
    def buscar_ticket(self):
        """Busca un ticket por su numero y muestra todo su detalle"""
        entrada = input("Numero de ticket a buscar: ").strip()
        if not entrada.isdigit():
            print("❌ Debes ingresar un numero de ticket valido")
            return
        id_ticket = int(entrada)
        
        ticket = self.ticket_dao.obtener_ticket_por_id(id_ticket)
        if not ticket:
            print(f"❌ No existe el ticket {formatear_id_ticket(id_ticket)}")
            return
        
        nombre_miembro = self.miembros[ticket['id_miembro_asignado']].get_nombre() \
            if ticket['id_miembro_asignado'] in self.miembros else 'Sin asignar'
        
        print("\n" + "="*60)
        print(f"DETALLE DEL TICKET {formatear_id_ticket(ticket['id_ticket'])}")
        print("="*60)
        print(f"Titulo         : {ticket['titulo']}")
        print(f"Descripcion    : {ticket['descripcion']}")
        print(f"Estado         : {ticket['estado'].upper()}")
        print(f"Categoria      : {NOMBRES_CATEGORIA.get(ticket['id_categoria'], 'DESCONOCIDO')}")
        print(f"Prioridad      : {NOMBRES_PRIORIDAD.get(ticket['id_prioridad'], 'DESCONOCIDO')}")
        print(f"Asignado a     : {nombre_miembro}")
        print(f"Cliente        : {ticket.get('nombre_cliente') or '-'}")
        print(f"Telefono       : {ticket.get('telefono_cliente') or '-'}")
        print(f"Area           : {ticket.get('area_cliente') or '-'}")
        print(f"Fecha creacion : {ticket['fecha_creacion']}")
        
        if ticket['estado'] == 'cerrado':
            print(f"Fecha cierre   : {ticket['fecha_cierre']}")
            print(f"Solucion       : {ticket.get('detalle_solucion') or '-'}")
        print("="*60)
    
    def ver_reportes(self):
        """Muestra estadisticas generales y permite exportarlas a CSV"""
        tickets = self.ticket_dao.obtener_todos_tickets()
        if not tickets:
            print("❌ No hay tickets para generar reportes")
            return
        
        resumen = self.generador_reportes.generar_resumen(tickets)
        
        print("\n" + "="*60)
        print("REPORTE GENERAL DE TICKETS")
        print("="*60)
        print(f"📊 Total: {resumen['total']}  |  Abiertos: {resumen['abiertos']}  |  Cerrados: {resumen['cerrados']}")
        print(f"⏱️  Tiempo promedio de resolucion: {resumen['tiempo_promedio_horas']:.1f} horas")
        
        print("\n📁 Por categoria:")
        for categoria, cantidad in resumen['por_categoria'].items():
            print(f"   {categoria}: {cantidad}")
        
        print("\n⚠️  Por prioridad:")
        for prioridad, cantidad in resumen['por_prioridad'].items():
            print(f"   {prioridad}: {cantidad}")
        
        print("\n👤 Por miembro:")
        for miembro, cantidad in resumen['por_miembro'].items():
            print(f"   {miembro}: {cantidad}")
        print("="*60)
        
        respuesta = input("\n¿Exportar todos los tickets a CSV? (s/n): ").strip().lower()
        if respuesta == 's':
            from datetime import datetime
            nombre_archivo = f"reporte_tickets_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
            if self.generador_reportes.exportar_csv(tickets, nombre_archivo):
                print(f"✅ Exportado a: {nombre_archivo}")
            else:
                print("❌ Error al exportar")
    
    #SALIDA
    def __str__(self):
        """Representacion en texto"""
        return "Aplicacion - Sistema de Clasificacion de Tickets TI"


if __name__ == '__main__':
    app = AppMain()
    app.menu_principal()
