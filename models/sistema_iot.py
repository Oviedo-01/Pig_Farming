from datetime import datetime
from models.alerta import Alerta

class SistemaIoT:
    """
    Orquestador principal del sistema IoT
    Coordina sensores, base de datos, ML y alertas
    Es el "cerebro" que conecta todos los componentes
    """
    
    def __init__(self):
        self.lista_sensores = []
        self.registros_datos = []
        self.modelo_ml = None
        self.base_datos = None
        self.alertas_recientes = {}  # Control de alertas duplicadas
        self.total_alertas_generadas = 0
    
    def registrar_modelo_datos(self, modelo_ml, base_datos):
        """
        Registra los componentes principales (ML y BD)
        """
        self.modelo_ml = modelo_ml
        self.base_datos = base_datos
        print("✅ Modelo ML y BaseDatos registrados en el sistema")
        return True
    
    def agregar_sensor(self, sensor):
        """
        Agrega un sensor al sistema y lo guarda en BD
        """
        self.lista_sensores.append(sensor)
        
        if self.base_datos:
            self.base_datos.guardar_sensor(sensor)
        
        print(f"✅ Sensor {sensor.id_sensor} agregado al sistema")
        return True
    
    def leer_sensores(self):
        """
        Lee datos de todos los sensores activos
        Retorna lista con todas las lecturas
        """
        datos_actuales = []
        
        for sensor in self.lista_sensores:
            if sensor.activo:
                dato = sensor.enviar_dato()
                datos_actuales.append(dato)
                self.registros_datos.append(dato)
        
        print(f"📊 Lectura completada: {len(datos_actuales)} sensores")
        return datos_actuales
    
    def enviar_datos_base_datos(self, datos):
        """
        Envía los datos leídos a la base de datos
        """
        if not self.base_datos:
            print("❌ Error: Base de datos no registrada")
            return False
        
        exito = 0
        for dato in datos:
            if self.base_datos.guardar_registro_sensor(dato):
                exito += 1
        
        print(f"💾 {exito}/{len(datos)} registros guardados en BD")
        return True
    
    def procesar_datos(self, datos):
        """
        Procesa datos con ML y detecta anomalías
        Retorna lista de anomalías encontradas
        """
        if not self.modelo_ml:
            print("⚠️ Advertencia: Modelo ML no registrado")
            return []
        
        # Detectar anomalías
        anomalias = self.modelo_ml.detectar_anomalias(datos)
        
        if anomalias:
            print(f"🚨 {len(anomalias)} anomalías detectadas")
        else:
            print("✅ No se detectaron anomalías")
        
        return anomalias
    
    def generar_alertas(self, anomalias):
        """
        Genera objetos Alerta a partir de anomalías detectadas
        y las guarda en la base de datos
        """
        alertas_generadas = []
        
        for i, anomalia in enumerate(anomalias):
            # Crear ID único para la alerta
            id_alerta = f"AL{datetime.now().strftime('%Y%m%d%H%M%S')}{i}"
            
            # Crear objeto Alerta
            alerta = Alerta(
                id_alerta=id_alerta,
                tipo=anomalia.get('tipo'),
                descripcion=anomalia.get('descripcion')
            )
            
            # Generar la alerta (mostrar)
            alerta.generar_alerta()
            
            # Guardar en BD
            if self.base_datos:
                self.base_datos.guardar_alerta(alerta)
            
            # Enviar notificación
            alerta.enviar_notificacion()
            
            alertas_generadas.append(alerta)
    
        # Incrementar contador total

        self.total_alertas_generadas += len(alertas_generadas)
        
        return alertas_generadas
    
    def monitorear_tiempo_real(self):
        """
        Ejecuta un ciclo completo de monitoreo
        Este es el método principal que se ejecutará periódicamente
        """
        print("\n" + "="*60)
        print("🔄 INICIANDO CICLO DE MONITOREO")
        print("="*60)
        
        # 1. Leer todos los sensores
        datos = self.leer_sensores()
        
        # 2. Guardar en base de datos
        self.enviar_datos_base_datos(datos)
        
        # 3. Procesar con ML (detectar anomalías)
        anomalias = self.procesar_datos(datos)
        
        # 4. Generar alertas si hay anomalías
        alertas = []
        if anomalias:
            alertas = self.generar_alertas(anomalias)
            
            # Obtener recomendaciones
            if self.modelo_ml:
                recomendaciones = self.modelo_ml.recomendar_accion(anomalias)
                print("\n💡 RECOMENDACIONES:")
                for rec in recomendaciones:
                    print(f"   {rec}")
        
        print("="*60)
        print("✅ CICLO DE MONITOREO COMPLETADO")
        print("="*60 + "\n")
        
        return {
            'datos': datos,
            'anomalias': anomalias,
            'alertas': alertas
        }
    
    def obtener_estadisticas(self):
        """
        Retorna estadísticas generales del sistema
        """
        sensores_activos = sum(1 for s in self.lista_sensores if s.activo)
        
        return {
            'total_sensores': len(self.lista_sensores),
            'sensores_activos': sensores_activos,
            'total_registros': len(self.registros_datos),
            'ml_entrenado': self.modelo_ml.entrenado if self.modelo_ml else False
        }
    
    def __str__(self):
        return f"SistemaIoT | Sensores: {len(self.lista_sensores)} | Registros: {len(self.registros_datos)}"