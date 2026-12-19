import mariadb
import os
from dotenv import load_dotenv

# Cargar las variables del archivo .env
load_dotenv()


def obtener_conexion():
    try:
        conexion = mariadb.connect(
            host=os.getenv("DB_HOST"),
            port=int(os.getenv("DB_PORT", 3306)),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )

        return conexion

    except mariadb.Error as error:
        print(f"Error al conectar con MariaDB: {error}")
        return None