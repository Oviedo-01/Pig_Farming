class Administrador:
    """
    Gestiona administradores del sistema
    Controla acceso, permisos y acciones administrativas
    """
    
    def __init__(self, nombre, usuario, contrasena):
        self.nombre = nombre
        self.usuario = usuario
        self.contrasena = contrasena
    
    def registrar_dato_manual(self, cerdo, tipo_dato, valor, base_datos=None):
        """Permite al admin registrar datos manualmente"""
        print(f"📝 Registrando dato manual:")
        print(f"   Cerdo: {cerdo.id_cerdo}")
        print(f"   Tipo: {tipo_dato}")
        print(f"   Valor: {valor}")
        
        if tipo_dato == "peso":
            cerdo.actualizar_peso(valor)
            if base_datos:
                base_datos.guardar_cerdo(cerdo)
        
        return True
    
    def generar_reporte(self, tipo_reporte, sistema_iot, base_datos):
        """Genera un reporte del sistema"""
        from models.reporte import Reporte
        from datetime import datetime, timedelta
        
        fecha_fin = datetime.now()
        
        if tipo_reporte == "diario":
            fecha_inicio = fecha_fin - timedelta(days=1)
        elif tipo_reporte == "semanal":
            fecha_inicio = fecha_fin - timedelta(weeks=1)
        elif tipo_reporte == "mensual":
            fecha_inicio = fecha_fin - timedelta(days=30)
        else:
            fecha_inicio = fecha_fin - timedelta(days=7)
        
        id_reporte = f"REP{datetime.now().strftime('%Y%m%d%H%M%S')}"
        reporte = Reporte(id_reporte, tipo_reporte, fecha_inicio, fecha_fin)
        
        estadisticas = sistema_iot.obtener_estadisticas()
        reporte.agregar_datos(estadisticas)
        
        if base_datos:
            base_datos.guardar_reporte(reporte)
        
        print(f"📊 Reporte {tipo_reporte} generado: {id_reporte}")
        return reporte
    
    def visualizar_dashboard(self):
        """Accede al dashboard del sistema"""
        print(f"👤 {self.nombre} ({self.usuario}) accediendo al dashboard")
        return True
    
    def gestionar_cerdo(self, accion, cerdo, base_datos=None):
        """Gestiona operaciones CRUD sobre cerdos"""
        if accion == "crear":
            print(f"➕ Creando cerdo: {cerdo.id_cerdo}")
            if base_datos:
                base_datos.guardar_cerdo(cerdo)
        
        elif accion == "actualizar":
            print(f"✏️ Actualizando cerdo: {cerdo.id_cerdo}")
            if base_datos:
                base_datos.guardar_cerdo(cerdo)
        
        elif accion == "consultar":
            print(f"🔍 Consultando cerdo: {cerdo.id_cerdo}")
            if base_datos:
                return base_datos.obtener_cerdo_por_id(cerdo.id_cerdo)
        
        return True
    
    def revisar_alertas(self, base_datos):
        """Revisa alertas no leídas del sistema"""
        if not base_datos:
            print("❌ Base de datos no disponible")
            return []
        
        alertas = base_datos.obtener_alertas_no_leidas()
        print(f"🚨 Alertas no leídas: {len(alertas)}")
        
        for alerta in alertas:
            print(f"   - {alerta['tipo']}: {alerta['descripcion']}")
        
        return alertas
    
    @staticmethod
    def validar_credenciales(usuario, contrasena, base_datos):
        """Valida las credenciales de login"""
        if not base_datos:
            return None
        
        admin_data = base_datos.verificar_credenciales(usuario, contrasena)
        
        if admin_data:
            return Administrador(
                nombre=admin_data['nombre'],
                usuario=admin_data['usuario'],
                contrasena=admin_data['contrasena']
            )
        
        return None
    
    def __str__(self):
        return f"Admin: {self.nombre} (@{self.usuario})"