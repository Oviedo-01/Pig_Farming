-- Base de datos para el sistema de porcicultura IoT
USE porcicultura_iot;

-- Tabla de administradores
CREATE TABLE IF NOT EXISTS administradores (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    usuario VARCHAR(50) UNIQUE NOT NULL,
    contrasena VARCHAR(255) NOT NULL,
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Tabla de cerdos
CREATE TABLE IF NOT EXISTS cerdos (
    id_cerdo VARCHAR(50) PRIMARY KEY,
    peso_actual DOUBLE NOT NULL,
    estado_salud VARCHAR(50) DEFAULT 'Saludable',
    fecha_registro DATETIME NOT NULL,
    ultima_actualizacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Tabla de sensores
CREATE TABLE IF NOT EXISTS sensores (
    id_sensor VARCHAR(50) PRIMARY KEY,
    tipo VARCHAR(50) NOT NULL,
    ubicacion VARCHAR(100) NOT NULL,
    activo BOOLEAN DEFAULT TRUE,
    fecha_instalacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Tabla de registros de sensores
CREATE TABLE IF NOT EXISTS registros_sensores (
    id_registro INT AUTO_INCREMENT PRIMARY KEY,
    id_sensor VARCHAR(50) NOT NULL,
    tipo VARCHAR(50) NOT NULL,
    valor DOUBLE NOT NULL,
    ubicacion VARCHAR(100),
    fecha_hora DATETIME NOT NULL,
    FOREIGN KEY (id_sensor) REFERENCES sensores(id_sensor) ON DELETE CASCADE,
    INDEX idx_fecha (fecha_hora),
    INDEX idx_sensor (id_sensor)
);

-- Tabla de alertas
CREATE TABLE IF NOT EXISTS alertas (
    id_alerta VARCHAR(50) PRIMARY KEY,
    tipo VARCHAR(50) NOT NULL,
    descripcion TEXT NOT NULL,
    fecha DATETIME NOT NULL,
    leida BOOLEAN DEFAULT FALSE,
    INDEX idx_fecha (fecha),
    INDEX idx_leida (leida)
);

-- Tabla de reportes
CREATE TABLE IF NOT EXISTS reportes (
    id_reporte VARCHAR(50) PRIMARY KEY,
    tipo_reporte VARCHAR(50) NOT NULL,
    fecha_inicio DATETIME NOT NULL,
    fecha_fin DATETIME NOT NULL,
    fecha_generacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    contenido JSON,
    INDEX idx_tipo (tipo_reporte)
);

-- Insertar un administrador por defecto (contraseña: admin123)
INSERT INTO administradores (nombre, usuario, contrasena) 
VALUES ('Administrador Sistema', 'admin', 'admin123')
ON DUPLICATE KEY UPDATE nombre = nombre;