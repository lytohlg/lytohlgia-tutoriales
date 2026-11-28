"""El mismo trabajo, pero con el SQL escrito a mano dentro de cadenas.

No es un ejemplo inventado: es la forma en la que empieza casi todo el mundo.
"""
import sqlite3

db = sqlite3.connect("tienda_cruda.db")
db.execute("DROP TABLE IF EXISTS clientes")
db.execute("CREATE TABLE clientes (id INTEGER PRIMARY KEY, nombre TEXT, ciudad TEXT)")

clientes = [
    ("Ana Torres", "Sevilla"),
    ("Luis O'Brien", "Dublín"),
    ("Marta Ruiz", "Bilbao"),
]

print("== 1. Insertar pegando el valor dentro de la consulta ==")
for nombre, ciudad in clientes:
    consulta = f"INSERT INTO clientes (nombre, ciudad) VALUES ('{nombre}', '{ciudad}')"
    print("SQL:", consulta)
    try:
        db.execute(consulta)
    except sqlite3.OperationalError as e:
        print("   ERROR:", e, "-> este cliente NO se guarda")
db.commit()

print()
print("== 2. Buscar un nombre corriente ==")
nombre = "Ana Torres"
consulta = f"SELECT id, nombre, ciudad FROM clientes WHERE nombre = '{nombre}'"
print("SQL:", consulta)
print("filas:", db.execute(consulta).fetchall())

print()
print("== 3. Buscar el apellido con apóstrofo ==")
nombre = "Luis O'Brien"
consulta = f"SELECT id, nombre, ciudad FROM clientes WHERE nombre = '{nombre}'"
print("SQL:", consulta)
try:
    print("filas:", db.execute(consulta).fetchall())
except sqlite3.OperationalError as e:
    print("   ERROR:", e)

print()
print("== 4. Y ahora lo que puede escribir alguien en un formulario ==")
nombre = "' OR '1'='1"
consulta = f"SELECT id, nombre, ciudad FROM clientes WHERE nombre = '{nombre}'"
print("SQL:", consulta)
filas = db.execute(consulta).fetchall()
print("filas devueltas:", len(filas))
print("   -> no ha buscado un nombre: ha devuelto TODA la tabla")
