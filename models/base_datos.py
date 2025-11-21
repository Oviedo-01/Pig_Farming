import mysql.connector
from mysql.connector import Error
from config import Config

class BaseDatos:
    """
    Clase para gestionar la conexión y operaciones con MySQL
    Maneja todas las operaciones CRUD de la base de datos
    """
    
    def __init__(self):
        """Inicializa la conexión usando la configuración"""
        self.config = Config.get_db_config()
        self.conexion = None
        self.cursor = None
        self.conectado = False
    
    def conectar(self):
        """Establece conexión con MySQL"""
        try:
            self.conexion = mysql.connector.connect(**self.config)
            
            if self.conexion.is_connected():
                self.cursor = self.conexion.cursor(dictionary=True)
                self.conectado = True
                print("✅ Conexión exitosa a MySQL")
                return True
        except Error as e:
            print(f"❌ Error de conexión: {e}")
            self.conectado = False
            return False
    
    def guardar_cerdo(self, cerdo):
        """Guarda o actualiza un cerdo en la BD"""
        if not self.conectado:
            self.conectar()
    
        try:
            query = """
                INSERT INTO cerdos (id_cerdo, peso_actual, estado_salud, corral, fecha_registro)
                VALUES (%s, %s, %s, %s, %s)
                ON DUPLICATE KEY UPDATE 
                peso_actual = VALUES(peso_actual),
                estado_salud = VALUES(estado_salud),
                corral = VALUES(corral)
            """
            valores = (cerdo.id_cerdo, cerdo.peso_actual, cerdo.estado_salud, cerdo.corral, cerdo.fecha_registro)
            self.cursor.execute(query, valores)
            self.conexion.commit()
            return True
        except Error as e:
            print(f"❌ Error al guardar cerdo: {e}")
            return False
    
    def obtener_cerdos(self):
        """Obtiene todos los cerdos de la BD"""
        if not self.conectado:
            self.conectar()
        
        try:
            self.cursor.execute("SELECT * FROM cerdos ORDER BY fecha_registro DESC")
            return self.cursor.fetchall()
        except Error as e:
            print(f"❌ Error al obtener cerdos: {e}")
            return []
    
    def obtener_cerdo_por_id(self, id_cerdo):
        """Obtiene un cerdo específico por su ID"""
        if not self.conectado:
            self.conectar()
        
        try:
            query = "SELECT * FROM cerdos WHERE id_cerdo = %s"
            self.cursor.execute(query, (id_cerdo,))
            return self.cursor.fetchone()
        except Error as e:
            print(f"❌ Error al obtener cerdo: {e}")
            return None
    
    def guardar_sensor(self, sensor):
        """Guarda o actualiza un sensor"""
        if not self.conectado:
            self.conectar()
        
        try:
            query = """
                INSERT INTO sensores (id_sensor, tipo, ubicacion, activo)
                VALUES (%s, %s, %s, %s)
                ON DUPLICATE KEY UPDATE 
                tipo = VALUES(tipo),
                ubicacion = VALUES(ubicacion),
                activo = VALUES(activo)
            """
            valores = (sensor.id_sensor, sensor.tipo, sensor.ubicacion, sensor.activo)
            self.cursor.execute(query, valores)
            self.conexion.commit()
            return True
        except Error as e:
            print(f"❌ Error al guardar sensor: {e}")
            return False
    
    def guardar_registro_sensor(self, registro):
        """Guarda un registro de lectura de sensor"""
        if not self.conectado:
            self.conectar()
        
        try:
            query = """
                INSERT INTO registros_sensores (id_sensor, tipo, valor, ubicacion, fecha_hora)
                VALUES (%s, %s, %s, %s, %s)
            """
            valores = (
                registro.get('id_sensor'),
                registro.get('tipo'),
                registro.get('valor'),
                registro.get('ubicacion'),
                registro.get('timestamp')
            )
            self.cursor.execute(query, valores)
            self.conexion.commit()
            return True
        except Error as e:
            print(f"❌ Error al guardar registro: {e}")
            return False
    
    def obtener_registros_sensores(self, limite=100):
        """Obtiene los últimos registros de sensores"""
        if not self.conectado:
            self.conectar()
        
        try:
            query = "SELECT * FROM registros_sensores ORDER BY fecha_hora DESC LIMIT %s"
            self.cursor.execute(query, (limite,))
            return self.cursor.fetchall()
        except Error as e:
            print(f"❌ Error al obtener registros: {e}")
            return []
    
    def guardar_alerta(self, alerta):
        """Guarda una alerta en la BD"""
        if not self.conectado:
            self.conectar()
        
        try:
            query = """
                INSERT INTO alertas (id_alerta, tipo, descripcion, fecha, leida)
                VALUES (%s, %s, %s, %s, %s)
            """
            valores = (alerta.id_alerta, alerta.tipo, alerta.descripcion, alerta.fecha, alerta.leida)
            self.cursor.execute(query, valores)
            self.conexion.commit()
            return True
        except Error as e:
            print(f"❌ Error al guardar alerta: {e}")
            return False
    
    def obtener_alertas_no_leidas(self):
        """Obtiene alertas no leídas"""
        if not self.conectado:
            self.conectar()
        
        try:
            query = "SELECT * FROM alertas WHERE leida = FALSE ORDER BY fecha DESC"
            self.cursor.execute(query)
            return self.cursor.fetchall()
        except Error as e:
            print(f"❌ Error al obtener alertas: {e}")
            return []
    
    def marcar_alerta_leida(self, id_alerta):
        """Marca una alerta como leída"""
        if not self.conectado:
            self.conectar()
        
        try:
            query = "UPDATE alertas SET leida = TRUE WHERE id_alerta = %s"
            self.cursor.execute(query, (id_alerta,))
            self.conexion.commit()
            return True
        except Error as e:
            print(f"❌ Error al marcar alerta: {e}")
            return False
    
    def guardar_reporte(self, reporte):
        """Guarda un reporte generado"""
        if not self.conectado:
            self.conectar()
        
        try:
            query = """
                INSERT INTO reportes (id_reporte, tipo_reporte, fecha_inicio, fecha_fin)
                VALUES (%s, %s, %s, %s)
            """
            valores = (reporte.id_reporte, reporte.tipo_reporte, reporte.fecha_inicio, reporte.fecha_fin)
            self.cursor.execute(query, valores)
            self.conexion.commit()
            return True
        except Error as e:
            print(f"❌ Error al guardar reporte: {e}")
            return False
    
    def verificar_credenciales(self, usuario, contrasena):
        """Verifica las credenciales de un administrador"""
        if not self.conectado:
            self.conectar()
        
        try:
            query = "SELECT * FROM administradores WHERE usuario = %s AND contrasena = %s"
            self.cursor.execute(query, (usuario, contrasena))
            return self.cursor.fetchone()
        except Error as e:
            print(f"❌ Error al verificar credenciales: {e}")
            return None
    
    def cerrar_conexion(self):
        """Cierra la conexión con la BD"""
        if self.conexion and self.conexion.is_connected():
            self.cursor.close()
            self.conexion.close()
            self.conectado = False
            print("✅ Conexión cerrada")

    def guardar_historial_peso(self, id_cerdo, peso, temp_promedio=None, humedad_promedio=None, fecha=None):
        """Guarda un registro en el histórico de pesos"""
        if not self.conectado:
            self.conectar()
        
        try:
            from datetime import datetime
            fecha_registro = fecha if fecha else datetime.now()
            
            # Evaluar si las condiciones son óptimas
            condiciones_optimas = False
            if temp_promedio and humedad_promedio:
                condiciones_optimas = (22 <= temp_promedio <= 25) and (65 <= humedad_promedio <= 75)
            
            query = """
                INSERT INTO historial_pesos 
                (id_cerdo, peso, fecha_registro, temp_promedio, humedad_promedio, condiciones_optimas)
                VALUES (%s, %s, %s, %s, %s, %s)
            """
            valores = (id_cerdo, peso, fecha_registro, temp_promedio, humedad_promedio, condiciones_optimas)
            self.cursor.execute(query, valores)
            self.conexion.commit()
            return True
        except Error as e:
            print(f"❌ Error al guardar histórico: {e}")
            return False
    
    def obtener_historial_peso(self, id_cerdo, limite=30):
        """Obtiene el histórico de pesos de un cerdo"""
        if not self.conectado:
            self.conectar()
        
        try:
            query = """
                SELECT * FROM historial_pesos 
                WHERE id_cerdo = %s 
                ORDER BY fecha_registro DESC 
                LIMIT %s
            """
            self.cursor.execute(query, (id_cerdo, limite))
            return self.cursor.fetchall()
        except Error as e:
            print(f"❌ Error al obtener histórico: {e}")
            return []
    
    def obtener_cerdos_por_corral(self, corral):
        """Obtiene todos los cerdos de un corral específico"""
        if not self.conectado:
            self.conectar()
        
        try:
            query = "SELECT * FROM cerdos WHERE corral = %s ORDER BY fecha_registro DESC"
            self.cursor.execute(query, (corral,))
            return self.cursor.fetchall()
        except Error as e:
            print(f"❌ Error al obtener cerdos del corral: {e}")
            return []
    
    def guardar_condiciones_diarias(self, corral, fecha, temp_prom, temp_min, temp_max, hum_prom, hum_min, hum_max, alertas=0):
        """Guarda las condiciones diarias de un corral"""
        if not self.conectado:
            self.conectar()
        
        try:
            query = """
                INSERT INTO condiciones_diarias 
                (corral, fecha, temp_promedio, temp_min, temp_max, humedad_promedio, humedad_min, humedad_max, alertas_generadas)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                ON DUPLICATE KEY UPDATE
                temp_promedio = VALUES(temp_promedio),
                temp_min = VALUES(temp_min),
                temp_max = VALUES(temp_max),
                humedad_promedio = VALUES(humedad_promedio),
                humedad_min = VALUES(humedad_min),
                humedad_max = VALUES(humedad_max),
                alertas_generadas = VALUES(alertas_generadas)
            """
            valores = (corral, fecha, temp_prom, temp_min, temp_max, hum_prom, hum_min, hum_max, alertas)
            self.cursor.execute(query, valores)
            self.conexion.commit()
            return True
        except Error as e:
            print(f"❌ Error al guardar condiciones: {e}")
            return False
    
    def __del__(self):
        """Destructor: cierra la conexión automáticamente"""
        self.cerrar_conexion()