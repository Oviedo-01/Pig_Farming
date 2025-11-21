from datetime import datetime, timedelta
import random

class GeneradorHistorico:
    """
    Genera datos históricos simulados para entrenar el ML
    Simula 90 días de datos de sensores y pesajes
    """
    
    def __init__(self, base_datos):
        self.base_datos = base_datos
    
    def generar_datos_cerdo(self, cerdo, dias=90):
        """
        Genera histórico de peso para un cerdo
        Simula diferentes escenarios de condiciones
        """
        print(f"\n🔄 Generando {dias} días de histórico para {cerdo.id_cerdo}...")
        
        peso_inicial = cerdo.peso_actual
        peso_actual = peso_inicial
        fecha_actual = datetime.now() - timedelta(days=dias)
        
        # Dividir en períodos con diferentes condiciones
        periodos = [
            {"dias": 30, "condiciones": "optimas", "temp": (22, 25), "hum": (65, 75), "ganancia_diaria": (0.7, 1.0)},
            {"dias": 30, "condiciones": "malas", "temp": (28, 31), "hum": (78, 85), "ganancia_diaria": (0.1, 0.4)},
            {"dias": 30, "condiciones": "regulares", "temp": (25, 27), "hum": (72, 78), "ganancia_diaria": (0.4, 0.7)}
        ]
        
        for periodo in periodos:
            for dia in range(periodo["dias"]):
                # Generar condiciones del día
                temp = random.uniform(*periodo["temp"])
                hum = random.uniform(*periodo["hum"])
                ganancia = random.uniform(*periodo["ganancia_diaria"])
                
                # Actualizar peso
                peso_actual += ganancia
                
                # Cada 7 días, registrar pesaje
                if dia % 7 == 0:
                    self.base_datos.guardar_historial_peso(
                        id_cerdo=cerdo.id_cerdo,
                        peso=round(peso_actual, 2),
                        temp_promedio=round(temp, 2),
                        humedad_promedio=round(hum, 2),
                        fecha=fecha_actual
                    )
                
                # Guardar condiciones diarias del corral
                self.base_datos.guardar_condiciones_diarias(
                    corral=cerdo.corral,
                    fecha=fecha_actual.date(),
                    temp_prom=round(temp, 2),
                    temp_min=round(temp - random.uniform(1, 3), 2),
                    temp_max=round(temp + random.uniform(1, 3), 2),
                    hum_prom=round(hum, 2),
                    hum_min=round(hum - random.uniform(3, 5), 2),
                    hum_max=round(hum + random.uniform(3, 5), 2),
                    alertas=random.randint(0, 3) if periodo["condiciones"] == "malas" else 0
                )
                
                fecha_actual += timedelta(days=1)
        
        # Actualizar peso final del cerdo
        cerdo.peso_actual = round(peso_actual, 2)
        self.base_datos.guardar_cerdo(cerdo)
        
        print(f"✅ Histórico generado: {peso_inicial}kg → {peso_actual:.2f}kg (+ {peso_actual - peso_inicial:.2f}kg en {dias} días)")
        return peso_actual
    
    def generar_para_todos_los_cerdos(self):
        """Genera histórico para todos los cerdos del sistema"""
        cerdos = self.base_datos.obtener_cerdos()
        
        if not cerdos:
            print("⚠️ No hay cerdos registrados para generar histórico")
            return
        
        print(f"\n📊 Generando histórico para {len(cerdos)} cerdos...")
        
        for cerdo_data in cerdos:
            from models.cerdo import Cerdo
            cerdo = Cerdo(
                id_cerdo=cerdo_data['id_cerdo'],
                peso_actual=cerdo_data['peso_actual'],
                estado_salud=cerdo_data['estado_salud'],
                corral=cerdo_data.get('corral', 'A')
            )
            
            self.generar_datos_cerdo(cerdo, dias=90)
        
        print("\n✅ Histórico completo generado para todos los cerdos")