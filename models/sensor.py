import random
from datetime import datetime

class Sensor:
    """
    Representa un sensor IoT que monitorea condiciones
    Genera datos simulados de temperatura, humedad, peso, etc.
    """
    
    def __init__(self, id_sensor, tipo, ubicacion):
        self.id_sensor = id_sensor
        self.tipo = tipo
        self.ubicacion = ubicacion
        self.activo = True
        # Valores base para simulación gradual
        self.valor_actual = self._inicializar_valor_base()

    def _inicializar_valor_base(self):
        """Inicializa valor base según tipo de sensor"""
        if self.tipo == "temperatura":
            return 24.0  # Temperatura inicial promedio
        elif self.tipo == "humedad":
            return 70.0  # Humedad inicial promedio
        elif self.tipo == "peso":
            return 75.0
        else:
            return 0
        
    def leer_dato(self):
        """
        Simula lectura con cambios graduales (más realista)
        """
        if not self.activo:
            return None
    
        if self.tipo == "temperatura":
            # Cambio gradual de -1 a +1 grado
            cambio = random.uniform(-1.0, 1.0)
            self.valor_actual = max(18.0, min(32.0, self.valor_actual + cambio))
            valor = round(self.valor_actual, 2)
    
        elif self.tipo == "humedad":
            # Cambio gradual de -2 a +2 %
            cambio = random.uniform(-2.0, 2.0)
            self.valor_actual = max(55.0, min(90.0, self.valor_actual + cambio))
            valor = round(self.valor_actual, 2)
    
        elif self.tipo == "peso":
            # Peso cambia muy poco
            cambio = random.uniform(-0.1, 0.1)
            self.valor_actual = max(50.0, min(120.0, self.valor_actual + cambio))
            valor = round(self.valor_actual, 2)
    
        elif self.tipo == "movimiento":
            # Movimiento sigue siendo aleatorio
            valor = random.choice([0, 1])
    
        else:
            valor = 0
    
        return valor
    
    def enviar_dato(self):
        """
        Lee el sensor y retorna un diccionario con toda la información
        """
        valor = self.leer_dato()
        
        return {
            "id_sensor": self.id_sensor,
            "tipo": self.tipo,
            "valor": valor,
            "ubicacion": self.ubicacion,
            "timestamp": datetime.now()
        }
    
    def activar(self):
        """Activa el sensor"""
        self.activo = True
        print(f"✅ Sensor {self.id_sensor} activado")
    
    def desactivar(self):
        """Desactiva el sensor"""
        self.activo = False
        print(f"⏸️ Sensor {self.id_sensor} desactivado")
    
    def __str__(self):
        estado = "🟢 Activo" if self.activo else "🔴 Inactivo"
        return f"Sensor {self.id_sensor} ({self.tipo}) | {self.ubicacion} | {estado}"