
-- =====================================================
-- AGROGESTION
-- Archivo: esquema.sql
-- Descripcion: Estructura de la base de datos
-- =====================================================

CREATE DATABASE IF NOT EXISTS agrogestion
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE agrogestion;

-- =====================================================
-- TABLA: usuarios
-- =====================================================

CREATE TABLE IF NOT EXISTS usuarios (
    id INT(11) NOT NULL AUTO_INCREMENT,
    nombre_completo VARCHAR(120) NOT NULL,
    cedula VARCHAR(20) NOT NULL,
    correo VARCHAR(150) NOT NULL,
    telefono VARCHAR(20) DEFAULT NULL,
    password_hash VARCHAR(255) NOT NULL,
    rol ENUM('administrador', 'cliente') NOT NULL DEFAULT 'cliente',
    estado ENUM('activo', 'suspendido') NOT NULL DEFAULT 'activo',
    fecha_registro TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    PRIMARY KEY (id),
    UNIQUE KEY cedula (cedula),
    UNIQUE KEY correo (correo)
) ENGINE=InnoDB
DEFAULT CHARSET=utf8mb4
COLLATE=utf8mb4_unicode_ci;

-- =====================================================
-- TABLA: animales
-- =====================================================

CREATE TABLE IF NOT EXISTS animales (
    id INT(11) NOT NULL AUTO_INCREMENT,
    usuario_id INT(11) DEFAULT NULL,
    codigo VARCHAR(30) NOT NULL,
    nombre VARCHAR(80) DEFAULT NULL,
    raza VARCHAR(60) DEFAULT NULL,
    sexo ENUM('Macho', 'Hembra') NOT NULL,
    fecha_nacimiento DATE DEFAULT NULL,
    color VARCHAR(50) DEFAULT NULL,
    peso DECIMAL(7,2) DEFAULT NULL,
    estado ENUM('Activo', 'Vendido', 'Fallecido') NOT NULL DEFAULT 'Activo',
    observaciones TEXT DEFAULT NULL,
    fecha_registro TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    fecha_venta DATE DEFAULT NULL,
    valor_venta DECIMAL(12,2) DEFAULT NULL,
    fecha_fallecimiento DATE DEFAULT NULL,
    motivo_fallecimiento VARCHAR(255) DEFAULT NULL,

    PRIMARY KEY (id),
    UNIQUE KEY codigo (codigo),
    KEY idx_animales_usuario_id (usuario_id),

    CONSTRAINT fk_animales_usuario
        FOREIGN KEY (usuario_id)
        REFERENCES usuarios (id)
        ON UPDATE CASCADE

) ENGINE=InnoDB
DEFAULT CHARSET=utf8mb4
COLLATE=utf8mb4_unicode_ci;
