#INICIO
"""
Modulo de logging en archivo de texto.
Registra las operaciones del sistema (crear ticket, cerrar ticket, errores) con fecha y hora.
Cumple el requisito del curso de persistencia de datos en archivos de texto (no solo BD).
"""
from datetime import datetime

RUTA_LOG = 'sistema_tickets.log'

def escribir_log(mensaje, ruta=RUTA_LOG):
    """Escribe una linea en el log de texto con fecha y hora. No detiene el programa si falla."""
    try:
        marca = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        with open(ruta, 'a', encoding='utf-8') as archivo:
            archivo.write(f"[{marca}] {mensaje}\n")
    except OSError as e:
        print(f"⚠️  No se pudo escribir en el log: {e}")
