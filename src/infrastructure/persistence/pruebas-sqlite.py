
import sqlite3

# 1. Crear o abrir la base de datos.
connection = sqlite3.connect("gestor_tareas.db")

# 2. Crear una tabla.
connection.execute(
    """
    CREATE TABLE IF NOT EXISTS prueba (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL
    )
    """
)

# 3. Insertar un registro.
connection.execute(
    "INSERT INTO prueba (nombre) VALUES (?)",
    ("Aprender SQLite",)
)

# 4. Guardar los cambios.
connection.commit()

# 5. Consultar los registros.
cursor = connection.execute(
    "SELECT id, nombre FROM prueba"
)

for row in cursor.fetchall():
    print(row)

# 6. Cerrar la conexión.
connection.close()
