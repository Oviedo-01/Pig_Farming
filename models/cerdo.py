from datetime import datetime

class Cerdo:
    """
    Representa un cerdo en el sistema de porcicultura
    Gestiona información de peso, salud, corral y datos del animal
    """
    
    def __init__(self, id_cerdo, peso_actual, estado_salud="Saludable", corral="A"):
        self.id_cerdo = id_cerdo
        self.peso_actual = float(peso_actual)
        self.estado_salud = estado_salud
        self.corral = corral
        self.fecha_registro = datetime.now()
    
    def actualizar_peso(self, nuevo_peso, base_datos=None, condiciones=None):
        """
        Actualiza el peso actual del cerdo y guarda en histórico
        """
        if nuevo_peso > 0:
            peso_anterior = self.peso_actual
            self.peso_actual = float(nuevo_peso)
            ganancia = nuevo_peso - peso_anterior
            
            # Guardar en histórico si hay BD
            if base_datos:
                base_datos.guardar_historial_peso(
                    id_cerdo=self.id_cerdo,
                    peso=nuevo_peso,
                    temp_promedio=condiciones.get('temp') if condiciones else None,
                    humedad_promedio=condiciones.get('humedad') if condiciones else None
                )
            
            print(f"✅ Peso actualizado: {peso_anterior}kg → {nuevo_peso}kg (Ganancia: {ganancia:+.2f}kg)")
            return True
        
        print("❌ Peso inválido")
        return False
    
    def calcular_ganancia_peso(self, peso_anterior):
        """Calcula la ganancia de peso desde un peso anterior"""
        ganancia = self.peso_actual - peso_anterior
        return round(ganancia, 2)
    
    def cambiar_estado_salud(self, nuevo_estado):
        """Cambia el estado de salud del cerdo"""
        estados_validos = ["Saludable", "Enfermo", "En tratamiento", "Crítico", "Recuperación"]
        
        if nuevo_estado in estados_validos:
            self.estado_salud = nuevo_estado
            print(f"✅ Estado actualizado a: {nuevo_estado}")
            return True
        
        print(f"❌ Estado inválido. Válidos: {', '.join(estados_validos)}")
        return False
    
    def cambiar_corral(self, nuevo_corral):
        """Cambia el cerdo de corral"""
        corrales_validos = ["A", "B", "C"]
        
        if nuevo_corral in corrales_validos:
            corral_anterior = self.corral
            self.corral = nuevo_corral
            print(f"✅ Cerdo movido: Corral {corral_anterior} → Corral {nuevo_corral}")
            return True
        
        print(f"❌ Corral inválido. Válidos: {', '.join(corrales_validos)}")
        return False
    
    def to_dict(self):
        """Convierte el objeto a diccionario para la BD"""
        return {
            'id_cerdo': self.id_cerdo,
            'peso_actual': self.peso_actual,
            'estado_salud': self.estado_salud,
            'corral': self.corral,
            'fecha_registro': self.fecha_registro
        }
    
    def __str__(self):
        return f"Cerdo {self.id_cerdo} [Corral {self.corral}] | {self.peso_actual}kg | {self.estado_salud}"