
from database.conexion import obtener_conexion


import uuid

# REGISTRAR ANIMAL CON CÓDIGO AUTOMÁTICO
def registrar_animal(usuario_id, nombre, raza, sexo,
                     fecha_nacimiento, color, peso, observaciones):

    conexion = obtener_conexion()

    if conexion is None:
        return False, "No se pudo conectar con la base de datos."

    try:
        cursor = conexion.cursor()

        # Código temporal único para insertar el registro
        codigo_temporal = "TEMP-" + uuid.uuid4().hex

        consulta = """
            INSERT INTO animales
            (usuario_id, codigo, nombre, raza, sexo,
             fecha_nacimiento, color, peso, observaciones)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """

        cursor.execute(
            consulta,
            (
                usuario_id, codigo_temporal, nombre, raza, sexo,
                fecha_nacimiento, color, peso, observaciones
            )
        )

        # Obtener el ID autoincremental de MariaDB
        animal_id = cursor.lastrowid

        # Generar el código definitivo
        codigo_final = f"AG-{animal_id:04d}"

        cursor.execute(
            "UPDATE animales SET codigo = ? WHERE id = ?",
            (codigo_final, animal_id)
        )

        conexion.commit()

        return True, f"Animal registrado correctamente. Código: {codigo_final}"

    except Exception as error:
        conexion.rollback()
        print(f"Error al registrar animal: {error}")
        return False, "No se pudo registrar el animal."

    finally:
        conexion.close()


# CONSULTAR ANIMALES DE UN USUARIO
def listar_animales(usuario_id):

    conexion = obtener_conexion()

    if conexion is None:
        return []

    try:
        cursor = conexion.cursor(dictionary=True)

        consulta = """
            SELECT id, codigo, nombre, raza, sexo,
                   fecha_nacimiento, color, peso,
                   estado, observaciones, fecha_registro
            FROM animales
           WHERE usuario_id = ? AND estado = 'Activo'
            ORDER BY fecha_registro DESC
        """

        cursor.execute(consulta, (usuario_id,))
        animales = cursor.fetchall()

        return animales

    except Exception as error:
        print(f"Error al consultar animales: {error}")
        return []

    finally:
        conexion.close()
        
        
# CAMBIAR ESTADO DE UN ANIMAL
def cambiar_estado_animal(usuario_id, animal_id, nuevo_estado,
                          fecha_evento=None, valor_venta=None,
                          motivo_fallecimiento=None):

    conexion = obtener_conexion()

    if conexion is None:
        return False, "No se pudo conectar con la base de datos."

    try:
        cursor = conexion.cursor()

        if nuevo_estado == "Vendido":

            consulta = """
                UPDATE animales
                SET estado = ?,
                    fecha_venta = ?,
                    valor_venta = ?,
                    fecha_fallecimiento = NULL,
                    motivo_fallecimiento = NULL
                WHERE id = ? AND usuario_id = ? AND estado = 'Activo'
            """

            cursor.execute(
                consulta,
                (nuevo_estado, fecha_evento, valor_venta,
                 animal_id, usuario_id)
            )

        elif nuevo_estado == "Fallecido":

            consulta = """
                UPDATE animales
                SET estado = ?,
                    fecha_fallecimiento = ?,
                    motivo_fallecimiento = ?,
                    fecha_venta = NULL,
                    valor_venta = NULL
                WHERE id = ? AND usuario_id = ? AND estado = 'Activo'
            """

            cursor.execute(
                consulta,
                (nuevo_estado, fecha_evento, motivo_fallecimiento,
                 animal_id, usuario_id)
            )

        else:
            return False, "Estado no permitido."

        if cursor.rowcount == 0:
            conexion.rollback()
            return False, "No se encontró el animal o ya no está activo."

        conexion.commit()
        return True, "Estado del animal actualizado correctamente."

    except Exception as error:
        conexion.rollback()
        print(f"Error al cambiar estado: {error}")
        return False, "No se pudo actualizar el estado del animal."

    finally:
        conexion.close()



# CONSULTAR HISTORIAL DE ANIMALES
def listar_historial_animales(usuario_id):

    conexion = obtener_conexion()

    if conexion is None:
        return []

    try:
        cursor = conexion.cursor(dictionary=True)

        consulta = """
            SELECT
                id,
                codigo,
                nombre,
                raza,
                sexo,
                peso,
                estado,
                fecha_venta,
                valor_venta,
                fecha_fallecimiento,
                motivo_fallecimiento
            FROM animales
            WHERE usuario_id = ?
              AND estado IN ('Vendido', 'Fallecido')
            ORDER BY fecha_registro DESC
        """

        cursor.execute(consulta, (usuario_id,))
        animales = cursor.fetchall()

        return animales

    except Exception as error:
        print(f"Error al consultar historial: {error}")
        return []

    finally:
        conexion.close()
