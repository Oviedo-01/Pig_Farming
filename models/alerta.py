from datetime import datetime

class Alerta:
    """
    Gestiona alertas del sistema cuando se detectan anomalías
    Tipos: temperatura_alta, peso_bajo, enfermedad, crítico
    """
    
    def __init__(self, id_alerta, tipo, descripcion, fecha=None):
        self.id_alerta = id_alerta
        self.tipo = tipo
        self.descripcion = descripcion
        self.fecha = fecha if fecha else datetime.now()
        self.leida = False
    
    def generar_alerta(self):
        """
        Genera y muestra la alerta en el sistema
        Retorna el mensaje formateado
        """
        mensaje = f"🚨 [{self.tipo.upper()}] {self.descripcion}"
        print(mensaje)
        return mensaje
    
    def enviar_notificacion(self, destinatario="administrador"):
        """
        Simula el envío de notificación (email, SMS, etc.)
        En producción aquí irían integraciones reales
        """
        print(f"📧 Notificación enviada a {destinatario}: {self.descripcion}")
        return True
    
    def marcar_como_leida(self):
        """Marca la alerta como leída"""
        self.leida = True
        print(f"✅ Alerta {self.id_alerta} marcada como leída")
    
    def obtener_datos(self):
        """Retorna los datos de la alerta como diccionario"""
        return {
            'id_alerta': self.id_alerta,
            'tipo': self.tipo,
            'descripcion': self.descripcion,
            'fecha': self.fecha,
            'leida': self.leida
        }
    
    def __str__(self):
        estado = "✓ Leída" if self.leida else "⚠ No leída"
        return f"Alerta {self.id_alerta} [{self.tipo}] | {self.descripcion} | {estado}"