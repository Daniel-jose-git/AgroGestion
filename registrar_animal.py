

import mariadb
import os
from dotenv import load_dotenv

load_dotenv()

try:
    conexion = mariadb.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", 3306)),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

    cursor = conexion.cursor()

    consulta = """
        INSERT INTO animales
        (codigo, nombre, raza, sexo, fecha_nacimiento, color, peso)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """

    datos = (
        "BOV-001",
        "Lucera",
        "Cebú",
        "Hembra",
        "2024-03-15",
        "Blanco",
        320.50
    )

    cursor.execute(consulta, datos)
    conexion.commit()

    print("¡Animal registrado correctamente!")

    cursor.close()
    conexion.close()

except mariadb.Error as error:
    print(f"Error al registrar el animal: {error}")
