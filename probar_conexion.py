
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

    print("¡Conexión exitosa con AgroGestión!")
    print("Python ya puede comunicarse con la base de datos.")

    conexion.close()

except mariadb.Error as error:
    print("No se pudo conectar con la base de datos.")
    print(f"Detalle del error: {error}")
