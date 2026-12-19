
from database.conexion import obtener_conexion

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)


# ========================================
# REGISTRO DE USUARIOS
# ========================================

def registrar_usuario(nombre, cedula, correo, telefono, password):

    conexion = obtener_conexion()

    if conexion is None:
        return False, "No se pudo conectar con la base de datos."

    try:
        cursor = conexion.cursor()

        password_hash = generate_password_hash(password)

        consulta = """
            INSERT INTO usuarios
            (nombre_completo, cedula, correo, telefono, password_hash)
            VALUES (?, ?, ?, ?, ?)
        """

        cursor.execute(
            consulta,
            (nombre, cedula, correo, telefono, password_hash)
        )

        conexion.commit()

        return True, "Usuario registrado correctamente."

    except Exception as error:
        conexion.rollback()

        if "Duplicate entry" in str(error):
            return False, "La cédula o el correo ya están registrados."

        print(f"Error al registrar usuario: {error}")
        return False, "Ocurrió un error al registrar el usuario."

    finally:
        conexion.close()


# ========================================
# VERIFICACIÓN DE USUARIOS
# ========================================

def verificar_usuario(correo, password):

    conexion = obtener_conexion()

    if conexion is None:
        return None

    try:
        cursor = conexion.cursor(dictionary=True)

        consulta = """
            SELECT id, nombre_completo, cedula, correo,
                   telefono, password_hash, rol, estado
            FROM usuarios
            WHERE correo = ?
        """

        cursor.execute(consulta, (correo,))
        usuario = cursor.fetchone()

        if usuario is None:
            return None

        if not check_password_hash(
            usuario["password_hash"], password
        ):
            return None

        return usuario

    except Exception as error:
        print(f"Error al verificar usuario: {error}")
        return None

    finally:
        conexion.close()



# CONTAR USUARIOS REGISTRADOS
def contar_usuarios():
    conexion = obtener_conexion()

    if conexion is None:
        return 0

    try:
        cursor = conexion.cursor()
        cursor.execute("SELECT COUNT(*) FROM usuarios")
        resultado = cursor.fetchone()

        return resultado[0] if resultado else 0

    except Exception as error:
        print(f"Error al contar usuarios: {error}")
        return 0

    finally:
        conexion.close()



# CONTAR CLIENTES ACTIVOS
def contar_clientes_activos():
    conexion = obtener_conexion()

    if conexion is None:
        return 0

    try:
        cursor = conexion.cursor()

        consulta = """
            SELECT COUNT(*)
            FROM usuarios
            WHERE rol = 'cliente'
            AND estado = 'activo'
        """

        cursor.execute(consulta)
        resultado = cursor.fetchone()

        return resultado[0] if resultado else 0

    except Exception as error:
        print(f"Error al contar clientes activos: {error}")
        return 0

    finally:
        conexion.close()



# LISTAR CLIENTES REGISTRADOS
def listar_clientes():
    conexion = obtener_conexion()

    if conexion is None:
        return []

    try:
        cursor = conexion.cursor(dictionary=True)

        consulta = """
            SELECT
                id,
                nombre_completo,
                cedula,
                correo,
                telefono,
                estado,
                fecha_registro
            FROM usuarios
            WHERE rol = 'cliente'
            ORDER BY fecha_registro DESC
        """

        cursor.execute(consulta)
        clientes = cursor.fetchall()

        return clientes

    except Exception as error:
        print(f"Error al consultar clientes: {error}")
        return []

    finally:
        conexion.close()


# CAMBIAR ESTADO DE UN CLIENTE
def cambiar_estado_cliente(usuario_id, nuevo_estado):
    if nuevo_estado not in ("activo", "suspendido"):
        return False

    conexion = obtener_conexion()

    if conexion is None:
        return False

    try:
        cursor = conexion.cursor()

        consulta = """
            UPDATE usuarios
            SET estado = ?
            WHERE id = ?
            AND rol = 'cliente'
        """

        cursor.execute(consulta, (nuevo_estado, usuario_id))
        conexion.commit()

        return cursor.rowcount > 0

    except Exception as error:
        conexion.rollback()
        print(f"Error al cambiar estado del cliente: {error}")
        return False

    finally:
        conexion.close()
