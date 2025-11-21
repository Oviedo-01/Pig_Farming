from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash
from config import Config
from models.base_datos import BaseDatos
from models.sistema_iot import SistemaIoT
from models.algoritmo_ml import AlgoritmoML
from models.administrador import Administrador
from models.cerdo import Cerdo
from utils.simulador import SimuladorSensores
from datetime import datetime, timedelta
import os

# Inicializar Flask
app = Flask(__name__)
app.config.from_object(Config)
app.secret_key = Config.SECRET_KEY

# Inicializar componentes del sistema
bd = BaseDatos()
bd.conectar()

ml = AlgoritmoML()
sistema_iot = SistemaIoT()
sistema_iot.registrar_modelo_datos(ml, bd)

# Simulador de sensores
simulador = SimuladorSensores(sistema_iot)
simulador.crear_sensores_demo()

# Entrenar modelo ML con datos simulados (inicial)
datos_entrenamiento = [{'temp': 24, 'peso': 75} for _ in range(100)]
ml.entrenar_modelo(datos_entrenamiento)

print("\n" + "="*60)
print("🚀 SISTEMA DE PORCICULTURA IoT INICIADO")
print("="*60 + "\n")


# ==================== RUTAS DE AUTENTICACIÓN ====================

@app.route('/')
def index():
    """Página de inicio - redirige al login"""
    if 'usuario' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    """Página de login"""
    if request.method == 'POST':
        usuario = request.form.get('usuario')
        contrasena = request.form.get('contrasena')
        
        # Validar credenciales
        admin = Administrador.validar_credenciales(usuario, contrasena, bd)
        
        if admin:
            session['usuario'] = admin.usuario
            session['nombre'] = admin.nombre
            flash('Bienvenido al sistema!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Usuario o contraseña incorrectos', 'error')
    
    return render_template('login.html')


@app.route('/logout')
def logout():
    """Cerrar sesión"""
    session.clear()
    flash('Sesión cerrada correctamente', 'info')
    return redirect(url_for('login'))


# ==================== RUTAS PRINCIPALES ====================

@app.route('/dashboard')
def dashboard():
    """Dashboard principal con estadísticas"""
    if 'usuario' not in session:
        return redirect(url_for('login'))
    
    # Obtener estadísticas del sistema
    stats = sistema_iot.obtener_estadisticas()
    
    # Obtener cerdos
    cerdos = bd.obtener_cerdos()
    
    # Obtener alertas no leídas
    alertas = bd.obtener_alertas_no_leidas()
    
    # Obtener últimos registros de sensores
    registros_recientes = bd.obtener_registros_sensores(limite=10)
    
    return render_template('dashboard.html',
                         usuario=session['nombre'],
                         stats=stats,
                         cerdos=cerdos,
                         alertas=alertas,
                         registros=registros_recientes)


# ==================== RUTAS DE CERDOS ====================

@app.route('/cerdos')
def cerdos():
    """Lista de todos los cerdos"""
    if 'usuario' not in session:
        return redirect(url_for('login'))
    
    lista_cerdos = bd.obtener_cerdos()
    return render_template('cerdos.html', 
                         usuario=session['nombre'],
                         cerdos=lista_cerdos)


@app.route('/cerdo/nuevo', methods=['GET', 'POST'])
def nuevo_cerdo():
    """Registrar nuevo cerdo"""
    if 'usuario' not in session:
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        id_cerdo = request.form.get('id_cerdo')
        peso = float(request.form.get('peso'))
        estado = request.form.get('estado_salud', 'Saludable')
        corral = request.form.get('corral', 'A')
        
        cerdo = Cerdo(id_cerdo, peso, estado, corral)
        
        if bd.guardar_cerdo(cerdo):
            # Generar histórico automáticamente
            from utils.generador_historico import GeneradorHistorico
            generador = GeneradorHistorico(bd)
            generador.generar_datos_cerdo(cerdo, dias=90)
            
            flash(f'Cerdo {id_cerdo} registrado en Corral {corral} con histórico de 90 días', 'success')
            return redirect(url_for('cerdos'))
        else:
            flash('Error al registrar cerdo', 'error')
    
    return render_template('cerdo_form.html', usuario=session['nombre'], accion='Nuevo')


@app.route('/cerdo/<id_cerdo>')
def ver_cerdo(id_cerdo):
    """Ver detalles de un cerdo específico"""
    if 'usuario' not in session:
        return redirect(url_for('login'))
    
    cerdo = bd.obtener_cerdo_por_id(id_cerdo)
    
    if not cerdo:
        flash('Cerdo no encontrado', 'error')
        return redirect(url_for('cerdos'))
    
    # Obtener histórico de pesos
    historico = bd.obtener_historial_peso(id_cerdo, limite=10)
    
    return render_template('cerdo_detalle.html',
                         usuario=session['nombre'],
                         cerdo=cerdo,
                         historico=historico)
@app.route('/cerdo/<id_cerdo>/actualizar-peso', methods=['POST'])
def actualizar_peso_cerdo(id_cerdo):
    """Actualiza el peso de un cerdo manualmente"""
    if 'usuario' not in session:
        return redirect(url_for('login'))
    
    cerdo_data = bd.obtener_cerdo_por_id(id_cerdo)
    
    if not cerdo_data:
        flash('Cerdo no encontrado', 'error')
        return redirect(url_for('cerdos'))
    
    nuevo_peso = float(request.form.get('nuevo_peso'))
    
    # Crear objeto cerdo
    cerdo = Cerdo(
        id_cerdo=cerdo_data['id_cerdo'],
        peso_actual=cerdo_data['peso_actual'],
        estado_salud=cerdo_data['estado_salud'],
        corral=cerdo_data.get('corral', 'A')
    )
    
    # Obtener condiciones actuales del corral (simplificado)
    condiciones = {
        'temp': 24.0,
        'humedad': 70.0
    }
    
    # Actualizar peso
    if cerdo.actualizar_peso(nuevo_peso, bd, condiciones):
        bd.guardar_cerdo(cerdo)
        flash(f'Peso actualizado: {cerdo_data["peso_actual"]}kg → {nuevo_peso}kg', 'success')
    else:
        flash('Error al actualizar peso', 'error')
    
    return redirect(url_for('ver_cerdo', id_cerdo=id_cerdo))


# ==================== RUTAS DE SENSORES ====================

@app.route('/sensores')
def sensores():
    """Lista de sensores del sistema"""
    if 'usuario' not in session:
        return redirect(url_for('login'))
    
    lista_sensores = sistema_iot.lista_sensores
    
    return render_template('sensores.html',
                         usuario=session['nombre'],
                         sensores=lista_sensores)


# ==================== RUTAS DE MONITOREO ====================

@app.route('/monitoreo')
def monitoreo():
    """Página de monitoreo en tiempo real"""
    if 'usuario' not in session:
        return redirect(url_for('login'))
    
    return render_template('monitoreo.html', usuario=session['nombre'])


@app.route('/api/monitoreo/ejecutar')
def ejecutar_monitoreo():
    """API: Ejecuta un ciclo de monitoreo y retorna resultados"""
    if 'usuario' not in session:
        return jsonify({'error': 'No autorizado'}), 401
    
    resultado = sistema_iot.monitorear_tiempo_real()
    
    # Convertir datetime a string para JSON
    datos_json = []
    for dato in resultado['datos']:
        datos_json.append({
            'id_sensor': dato['id_sensor'],
            'tipo': dato['tipo'],
            'valor': dato['valor'],
            'ubicacion': dato['ubicacion'],
            'timestamp': dato['timestamp'].strftime('%Y-%m-%d %H:%M:%S')
        })
    
    return jsonify({
        'success': True,
        'datos': datos_json,
        'total_anomalias': len(resultado['anomalias']),
        'total_alertas': len(resultado['alertas'])
    })


@app.route('/api/sensores/datos')
def obtener_datos_sensores():
    """API: Obtiene últimos datos de sensores"""
    if 'usuario' not in session:
        return jsonify({'error': 'No autorizado'}), 401
    
    registros = bd.obtener_registros_sensores(limite=50)
    return jsonify(registros)


# ==================== RUTAS DE ALERTAS ====================

@app.route('/alertas')
def alertas():
    """Página de alertas del sistema"""
    if 'usuario' not in session:
        return redirect(url_for('login'))
    
    alertas_no_leidas = bd.obtener_alertas_no_leidas()
    
    return render_template('alertas.html',
                         usuario=session['nombre'],
                         alertas=alertas_no_leidas)


@app.route('/alerta/<id_alerta>/marcar-leida')
def marcar_alerta_leida(id_alerta):
    """Marca una alerta como leída"""
    if 'usuario' not in session:
        return redirect(url_for('login'))
    
    if bd.marcar_alerta_leida(id_alerta):
        flash('Alerta marcada como leída', 'success')
    else:
        flash('Error al actualizar alerta', 'error')
    
    return redirect(url_for('alertas'))


# ==================== RUTAS DE REPORTES ====================

@app.route('/reportes')
def reportes():
    """Página de reportes"""
    if 'usuario' not in session:
        return redirect(url_for('login'))
    
    return render_template('reportes.html', usuario=session['nombre'])


@app.route('/reporte/generar', methods=['POST'])
def generar_reporte():
    """Genera un reporte según el tipo solicitado"""
    if 'usuario' not in session:
        return redirect(url_for('login'))
    
    tipo_reporte = request.form.get('tipo_reporte', 'semanal')
    
    admin = Administrador(session['nombre'], session['usuario'], '')
    reporte = admin.generar_reporte(tipo_reporte, sistema_iot, bd)
    
    flash(f'Reporte {tipo_reporte} generado exitosamente', 'success')
    return redirect(url_for('reportes'))


# ==================== RUTAS DE PREDICCIONES ML ====================

@app.route('/predicciones')
def predicciones():
    """Página de predicciones ML"""
    if 'usuario' not in session:
        return redirect(url_for('login'))
    
    cerdos = bd.obtener_cerdos()
    return render_template('predicciones.html',
                         usuario=session['nombre'],
                         cerdos=cerdos)


@app.route('/api/predecir-peso', methods=['POST'])
def predecir_peso():
    """API: Predice el peso futuro de un cerdo"""
    if 'usuario' not in session:
        return jsonify({'error': 'No autorizado'}), 401
    
    data = request.get_json()
    cerdo_id = data.get('cerdo_id')
    dias_futuros = int(data.get('dias_futuros', 7))
    
    cerdo = bd.obtener_cerdo_por_id(cerdo_id)
    
    if not cerdo:
        return jsonify({'error': 'Cerdo no encontrado'}), 404
    
    prediccion = ml.predecir_peso(cerdo_id, cerdo['peso_actual'], dias_futuros)
    
    return jsonify(prediccion)


# ==================== MANEJO DE ERRORES ====================

@app.errorhandler(404)
def page_not_found(e):
    """Página no encontrada"""
    return render_template('404.html'), 404


@app.errorhandler(500)
def internal_error(e):
    """Error interno del servidor"""
    return render_template('500.html'), 500


# ==================== INICIAR APLICACIÓN ====================

if __name__ == '__main__':
    print("\n🌐 Servidor Flask iniciando...")
    print("📍 URL: http://127.0.0.1:5000")
    print("👤 Usuario por defecto: admin | Contraseña: admin123")
    print("\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)