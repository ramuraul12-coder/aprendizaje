lineas = [
    "192.168.0.1 GET /inicio 200",
    "192.168.0.2 GET /contacto 404",
    "192.168.0.1 GET /inicio 200",
    "192.168.0.3 POST /login 500",
    "192.168.0.2 GET /inicio 200",
]

conteo = { "200": 0, "404": 0 , "500" : 0}

for linea in lineas:
    print(f"Línea: {linea}")
    nivel = linea.split()[3]
    print(f"Código encontrado: {nivel}")
    conteo[nivel] += 1
    print(f"Conteo ahora: {conteo}")
    print("---")

for n, c in conteo.items():
    print(f"{n}: {c}")


