#INICIO
import mysql.connector
from mysql.connector import Error

#PROCESO
def probar_conexion():
    """Prueba la conexion a MySQL directamente"""
    print("\n" + "="*60)
    print("PRUEBA DE CONEXION A BASE DE DATOS")
    print("="*60)
    
    try:
        # Conexion directa
        conexion = mysql.connector.connect(
            host='localhost',
            user='root',
            password='root',
            database='db_clasificador_tickets',
            port=3306
        )
        
        if conexion.is_connected():
            print("\n✅ Conexion exitosa a MySQL\n")
            
            cursor = conexion.cursor()
            
            # Total de tickets
            cursor.execute("SELECT COUNT(*) FROM tickets")
            cantidad_tickets = cursor.fetchone()[0]
            print(f"📊 Total de tickets en BD: {cantidad_tickets}")
            
            # Total de miembros
            cursor.execute("SELECT COUNT(*) FROM miembros")
            cantidad_miembros = cursor.fetchone()[0]
            print(f"👥 Total de miembros en BD: {cantidad_miembros}")
            
            # Total de categorias
            cursor.execute("SELECT COUNT(*) FROM categorias")
            cantidad_categorias = cursor.fetchone()[0]
            print(f"📁 Total de categorias: {cantidad_categorias}")
            
            # Listar miembros
            print("\n--- MIEMBROS ---")
            cursor.execute("SELECT id_miembro, nombre, departamento FROM miembros")
            for miembro in cursor.fetchall():
                print(f"  {miembro[0]}. {miembro[1]} ({miembro[2]})")
            
            # Tickets abiertos vs cerrados
            print("\n--- ESTADO DE TICKETS ---")
            cursor.execute("SELECT estado, COUNT(*) FROM tickets GROUP BY estado")
            for estado, cantidad in cursor.fetchall():
                print(f"  {estado.upper()}: {cantidad}")
            
            cursor.close()
            conexion.close()
            
            print("\n" + "="*60)
            print("✅ Prueba completada exitosamente")
            print("="*60 + "\n")
            
    except Error as e:
        print(f"\n❌ Error: {e}")
        print("\nVerifica:")
        print("  ✓ MySQL este corriendo")
        print("  ✓ Usuario: root")
        print("  ✓ Contraseña: root")
        print("  ✓ Base de datos: db_clasificador_tickets")
        print("="*60 + "\n")

#SALIDA
if __name__ == '__main__':
    probar_conexion()
