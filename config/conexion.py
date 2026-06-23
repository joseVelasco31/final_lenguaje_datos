#INICIO
try:
    import mysql.connector
    from mysql.connector import Error
except ImportError:
    print("Error: instala mysql-connector-python con: pip install mysql-connector-python")
    exit(1)

class Conexion:    
    def __init__(self, host='localhost', usuario='root', contrasena='System12asdf', base_datos='db_clasificador_tickets', puerto=3306):
        self.host = host
        self.usuario = usuario
        self.contrasena = contrasena
        self.base_datos = base_datos
        self.puerto = puerto
        self.conexion = None
        self.cursor = None
    
    #PROCESO
    def conectar(self):
        try:
            self.conexion = mysql.connector.connect(
                host=self.host,
                user=self.usuario,
                password=self.contrasena,
                database=self.base_datos,
                port=self.puerto
            )
            if self.conexion.is_connected():
                self.cursor = self.conexion.cursor(dictionary=True)
                print("✅ Conexion exitosa a MySQL")
                return True
        except Error as e:
            print(f"❌ Error al conectar: {e}")
            return False
    
    def desconectar(self):
        if self.conexion and self.conexion.is_connected():
            self.cursor.close()
            self.conexion.close()
            print("✅ Conexion cerrada")
    
    def ejecutar_consulta(self, consulta, parametros=None):
        try:
            if parametros:
                self.cursor.execute(consulta, parametros)
            else:
                self.cursor.execute(consulta)
            self.conexion.commit()
            return True
        except Error as e:
            print(f"❌ Error en consulta: {e}")
            return False
    
    def obtener_resultados(self, consulta, parametros=None):
        try:
            if parametros:
                self.cursor.execute(consulta, parametros)
            else:
                self.cursor.execute(consulta)
            return self.cursor.fetchall()
        except Error as e:
            print(f"❌ Error en consulta: {e}")
            return None
    
    def obtener_cursor(self):
        return self.cursor
    
    #SALIDA
    def __str__(self):
        estado = "Conectado" if self.conexion and self.conexion.is_connected() else "Desconectado"
        return f"Conexion MySQL - {self.base_datos} ({estado})"
