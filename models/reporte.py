from datetime import datetime

class Reporte:
    """
    Genera reportes del sistema con datos estadísticos
    Tipos: diario, semanal, mensual, personalizado
    """
    
    def __init__(self, id_reporte, tipo_reporte, fecha_inicio, fecha_fin):
        self.id_reporte = id_reporte
        self.tipo_reporte = tipo_reporte
        self.fecha_inicio = fecha_inicio
        self.fecha_fin = fecha_fin
        self.datos = []
        self.fecha_generacion = datetime.now()
    
    def agregar_datos(self, datos):
        """Agrega datos al reporte"""
        self.datos.append(datos)
    
    def generar_resumen(self):
        """
        Genera un resumen estadístico del reporte
        """
        resumen = {
            'id_reporte': self.id_reporte,
            'tipo': self.tipo_reporte,
            'periodo': f"{self.fecha_inicio} - {self.fecha_fin}",
            'total_registros': len(self.datos),
            'fecha_generacion': self.fecha_generacion
        }
        return resumen
    
    def exportar_pdf(self):
        """
        Simula exportación a PDF
        En producción usaría librerías como ReportLab o FPDF
        """
        nombre_archivo = f"reporte_{self.id_reporte}_{datetime.now().strftime('%Y%m%d')}.pdf"
        print(f"📄 Exportando reporte a PDF: {nombre_archivo}")
        # Aquí iría la lógica real de exportación
        return nombre_archivo
    
    def exportar_excel(self):
        """
        Simula exportación a Excel
        En producción usaría pandas o openpyxl
        """
        nombre_archivo = f"reporte_{self.id_reporte}_{datetime.now().strftime('%Y%m%d')}.xlsx"
        print(f"📊 Exportando reporte a Excel: {nombre_archivo}")
        # Aquí iría la lógica real de exportación
        return nombre_archivo
    
    def calcular_estadisticas(self):
        """
        Calcula estadísticas básicas de los datos
        """
        if not self.datos:
            return None
        
        # Aquí irían cálculos estadísticos reales
        estadisticas = {
            'total_datos': len(self.datos),
            'tipo_reporte': self.tipo_reporte,
            'periodo': f"{self.fecha_inicio} a {self.fecha_fin}"
        }
        return estadisticas
    
    def __str__(self):
        return f"Reporte {self.id_reporte} ({self.tipo_reporte}) | {self.fecha_inicio} - {self.fecha_fin}"