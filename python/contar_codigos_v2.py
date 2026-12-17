lineas = [
    "192.168.0.1 GET /inicio 200",
    "192.168.0.2 GET /contacto 404",
    "192.168.0.1 GET /inicio 200",
    "192.168.0.3 POST /login 500",
    "192.168.0.2 GET /inicio 200",
    "192.168.0.4 GET /admin 403",
    "192.168.0.5 GET /viejo 301"
]

conteo = {}

for linea in lineas:
    codigo = linea.split()[3]
    if codigo not in conteo:
        conteo[codigo] = 0
    conteo[codigo] += 1

for n, c in conteo.items():
    print(f"{n}: {c}")


