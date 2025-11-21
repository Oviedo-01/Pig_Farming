from datetime import datetime

class RegistroSensor:
    """
    Almacena y gestiona registros individuales de lecturas de sensores
    Sirve como histórico de todas las mediciones
    """
    
    def __init__(self, id_registro, fecha_hora, valor):
        self.id_registro = id_registro
        self.fecha_hora = fecha_hora if fecha_hora else datetime.now()
        self.valor = valor
    
    def almacenar_registro(self, base_datos):
        """
        Guarda el registro en la base de datos
        """
        try:
            datos = {
                'id_registro': self.id_registro,
                'fecha_hora': self.fecha_hora,
                'valor': self.valor
            }
            base_datos.guardar_registro_sensor(datos)
            return True
        except Exception as e:
            print(f"❌ Error al almacenar registro: {e}")
            return False
    
    def obtener_valor(self):
        """Retorna el valor del registro"""
        return self.valor
    
    def obtener_fecha(self):
        """Retorna la fecha y hora del registro"""
        return self.fecha_hora
    
    def __str__(self):
        fecha_str = self.fecha_hora.strftime('%Y-%m-%d %H:%M:%S')
        return f"Registro #{self.id_registro} | {self.valor} | {fecha_str}"