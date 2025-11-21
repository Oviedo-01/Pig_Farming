import time
from models.sensor import Sensor

class SimuladorSensores:
    """
    Simula múltiples sensores IoT generando datos automáticamente
    Útil para pruebas sin hardware real
    """
    
    def __init__(self, sistema_iot):
        self.sistema_iot = sistema_iot
        self.sensores_creados = []
    
    def crear_sensores_demo(self):
        """Crea sensores de demostración"""
        print("\n🏗️ Creando sensores de demostración...")
        
        sensores_config = [
            # Corral A
            ("TEMP_A01", "temperatura", "Corral A"),
            ("HUM_A01", "humedad", "Corral A"),
            ("MOV_A01", "movimiento", "Corral A"),
            
            # Corral B
            ("TEMP_B01", "temperatura", "Corral B"),
            ("HUM_B01", "humedad", "Corral B"),
            ("MOV_B01", "movimiento", "Corral B"),
            
            # Corral C
            ("TEMP_C01", "temperatura", "Corral C"),
            ("HUM_C01", "humedad", "Corral C"),
            ("MOV_C01", "movimiento", "Corral C"),
        ]
        
        for id_sensor, tipo, ubicacion in sensores_config:
            sensor = Sensor(id_sensor, tipo, ubicacion)
            self.sistema_iot.agregar_sensor(sensor)
            self.sensores_creados.append(sensor)
        
        print(f"✅ {len(self.sensores_creados)} sensores creados")
        return self.sensores_creados
    
    def simular_ciclo_continuo(self, ciclos=5, intervalo=3):
        """Simula lecturas continuas"""
        print(f"\n🔄 Simulación continua ({ciclos} ciclos)")
        print(f"⏱️ Intervalo: {intervalo} segundos\n")
        
        for i in range(ciclos):
            print(f"\n--- CICLO {i+1}/{ciclos} ---")
            resultado = self.sistema_iot.monitorear_tiempo_real()
            
            print(f"\n📊 Resumen:")
            print(f"   Datos: {len(resultado['datos'])}")
            print(f"   Anomalías: {len(resultado['anomalias'])}")
            print(f"   Alertas: {len(resultado['alertas'])}")
            
            if i < ciclos - 1:
                print(f"\n⏳ Esperando {intervalo}s...")
                time.sleep(intervalo)
        
        print("\n✅ Simulación completada")
    
    def simular_anomalia_temperatura(self):
        """Simula anomalía de temperatura"""
        print("\n🔥 Simulando anomalía...")
        
        for sensor in self.sensores_creados:
            if sensor.tipo == "temperatura":
                dato_anomalo = {
                    'id_sensor': sensor.id_sensor,
                    'tipo': 'temperatura',
                    'valor': 32.5,
                    'ubicacion': sensor.ubicacion,
                    'timestamp': sensor.enviar_dato()['timestamp']
                }
                
                anomalias = self.sistema_iot.procesar_datos([dato_anomalo])
                if anomalias:
                    self.sistema_iot.generar_alertas(anomalias)
                
                break
        
        print("✅ Simulación completada")
    
    def obtener_estadisticas_sensores(self):
        """Estadísticas de sensores"""
        tipos = {}
        for sensor in self.sensores_creados:
            tipos[sensor.tipo] = tipos.get(sensor.tipo, 0) + 1
        
        print("\n📊 Estadísticas:")
        for tipo, cantidad in tipos.items():
            print(f"   {tipo}: {cantidad}")
        
        return tipos
    
    def desactivar_sensor(self, id_sensor):
        """Desactiva un sensor"""
        for sensor in self.sensores_creados:
            if sensor.id_sensor == id_sensor:
                sensor.desactivar()
                return True
        return False
    
    def activar_sensor(self, id_sensor):
        """Activa un sensor"""
        for sensor in self.sensores_creados:
            if sensor.id_sensor == id_sensor:
                sensor.activar()
                return True
        return False