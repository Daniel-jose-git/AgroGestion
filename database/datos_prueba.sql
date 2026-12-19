
-- =====================================================
-- AGROGESTION
-- Archivo: datos_prueba.sql
-- Descripcion: Registros de ejemplo para pruebas
-- =====================================================

USE agrogestion;

-- =====================================================
-- USUARIO DE PRUEBA
-- =====================================================

INSERT INTO usuarios (
    nombre_completo,
    cedula,
    correo,
    telefono,
    password_hash,
    rol,
    estado
) VALUES (
    'Usuario de Prueba',
    '9999999999',
    'prueba@agrogestion.com',
    '3000000000',
    'HASH_DE_PRUEBA_NO_VALIDO_PARA_LOGIN',
    'cliente',
    'activo'
);

-- Guardar el ID del usuario recién creado
SET @usuario_prueba = LAST_INSERT_ID();

-- =====================================================
-- ANIMAL DE PRUEBA
-- =====================================================

INSERT INTO animales (
    usuario_id,
    codigo,
    nombre,
    raza,
    sexo,
    fecha_nacimiento,
    color,
    peso,
    estado,
    observaciones
) VALUES (
    @usuario_prueba,
    'PRUEBA-001',
    'Luna',
    'Brahman',
    'Hembra',
    '2024-05-10',
    'Blanca',
    280.00,
    'Activo',
    'Animal de ejemplo para pruebas de AgroGestion.'
);
