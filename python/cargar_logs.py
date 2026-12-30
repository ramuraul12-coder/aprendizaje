import sqlite3

conexion = sqlite3.connect("logs.db")
cursor = conexion.cursor()

cursor.execute("DROP TABLE IF EXISTS accesos")
cursor.execute("CREATE TABLE accesos (fecha TEXT, hora TEXT, metodo TEXT, codigo INTEGER, ruta TEXT)")

nombre = "acceso.log"
with open(nombre) as archivo:
    for linea in archivo:
        partes = linea.split()
        cursor.execute("INSERT INTO accesos VALUES (?, ?, ?, ?, ?)", (partes[0], partes[1], partes[2], int(partes[3]), partes[4]))

conexion.commit()

# PASO 3: escribe tu consulta: cuántas peticiones hay por cada código, de mayor a menor
cursor.execute("select codigo, count(*) as total_codigos from accesos group by codigo order by total_codigos DESC")
for fila in cursor.fetchall():
    print(fila)

conexion.close()
