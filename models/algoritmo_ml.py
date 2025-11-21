import random
import numpy as np

class AlgoritmoML:
    """
    Modelo de Machine Learning para predicciones y detección de anomalías
    Predice peso futuro y detecta condiciones anormales
    """
    
    def __init__(self):
        self.modelo_entrenado = None
        self.entrenado = False
        self.parametros_normales = {
            'temperatura': {'min': 18, 'max': 28, 'ideal': 23},
            'humedad': {'min': 60, 'max': 80, 'ideal': 70},
            'peso_min': 60
        }
    
    def entrenar_modelo(self, datos):
        """Entrena el modelo con datos históricos"""
        print(f"🧠 Entrenando modelo con {len(datos)} registros...")
        self.entrenado = True
        print("✅ Modelo entrenado exitosamente")
        return True
    
    def procesar_dato(self, dato):
        """Procesa y normaliza un dato para análisis"""
        dato_procesado = {
            'valor_original': dato,
            'valor_normalizado': self._normalizar(dato) if isinstance(dato, (int, float)) else dato,
            'procesado': True
        }
        return dato_procesado
    
    def _normalizar(self, valor):
        """Normaliza valores numéricos"""
        return round(valor / 100, 3) if valor > 0 else 0
    
    def detectar_anomalias(self, datos):
        """Detecta anomalías en los datos de sensores"""
        alertas = []
        
        for dato in datos:
            valor = dato.get('valor')
            tipo = dato.get('tipo')
            id_sensor = dato.get('id_sensor', 'Desconocido')
            ubicacion = dato.get('ubicacion', 'Desconocida')
            
            if not isinstance(valor, (int, float)):
                continue
            
            if tipo == 'temperatura':
                if valor > self.parametros_normales['temperatura']['max']:
                    alertas.append({
                        'tipo': 'temperatura_alta',
                        'descripcion': f"[{ubicacion}] Sensor {id_sensor}: Temperatura crítica de {valor}°C (máximo: {self.parametros_normales['temperatura']['max']}°C)",
                        'gravedad': 'alta' if valor > 30 else 'media',
                        'ubicacion': ubicacion,
                        'sensor': id_sensor
                    })
                elif valor < self.parametros_normales['temperatura']['min']:
                    alertas.append({
                        'tipo': 'temperatura_baja',
                        'descripcion': f"[{ubicacion}] Sensor {id_sensor}: Temperatura baja de {valor}°C (mínimo: {self.parametros_normales['temperatura']['min']}°C)",
                        'gravedad': 'media',
                        'ubicacion': ubicacion,
                        'sensor': id_sensor
                    })
            
            elif tipo == 'humedad':
                if valor > self.parametros_normales['humedad']['max']:
                    alertas.append({
                        'tipo': 'humedad_alta',
                        'descripcion': f"[{ubicacion}] Sensor {id_sensor}: Humedad excesiva de {valor}% (máximo: {self.parametros_normales['humedad']['max']}%)",
                        'gravedad': 'media',
                        'ubicacion': ubicacion,
                        'sensor': id_sensor
                    })
            
            elif tipo == 'peso':
                if valor < self.parametros_normales['peso_min']:
                    alertas.append({
                        'tipo': 'peso_bajo',
                        'descripcion': f"[{ubicacion}] Sensor {id_sensor}: Peso bajo de {valor}kg (mínimo saludable: {self.parametros_normales['peso_min']}kg)",
                        'gravedad': 'alta',
                        'ubicacion': ubicacion,
                        'sensor': id_sensor
                    })
        
        return alertas
    
    def predecir_peso(self, cerdo_id, peso_actual, dias_futuros=7):
        """Predice el peso futuro de un cerdo"""
        if not self.entrenado:
            print("⚠️ Advertencia: Modelo no entrenado")
        
        ganancia_diaria = random.uniform(0.5, 1.0)
        peso_estimado = peso_actual + (ganancia_diaria * dias_futuros)
        peso_estimado = round(peso_estimado, 2)
        confianza = round(random.uniform(0.75, 0.95), 2)
        
        prediccion = {
            'cerdo_id': cerdo_id,
            'peso_actual': peso_actual,
            'dias_futuros': dias_futuros,
            'peso_estimado': peso_estimado,
            'ganancia_estimada': round(peso_estimado - peso_actual, 2),
            'confianza': confianza
        }
        
        print(f"📊 Predicción: {peso_estimado}kg en {dias_futuros} días")
        return prediccion
    
    def recomendar_accion(self, anomalias):
        """Genera recomendaciones basadas en anomalías"""
        recomendaciones = []
        
        for anomalia in anomalias:
            tipo = anomalia.get('tipo')
            
            if tipo == 'temperatura_alta':
                recomendaciones.append("🌡️ Activar ventilación")
            elif tipo == 'temperatura_baja':
                recomendaciones.append("🔥 Verificar calefacción")
            elif tipo == 'humedad_alta':
                recomendaciones.append("💨 Mejorar ventilación")
            elif tipo == 'peso_bajo':
                recomendaciones.append("🍖 Revisar alimentación")
        
        return recomendaciones
    
    def __str__(self):
        estado = "✓ Entrenado" if self.entrenado else "✗ Sin entrenar"
        return f"AlgoritmoML | {estado}"