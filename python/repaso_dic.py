conteo = {"INFO": 0, "WARNING": 0, "ERROR": 0}

linea = "2026-12-04 01:40 WARNING Disco lleno"
nivel = linea.split()[2]
conteo[nivel] += 1

for n, c in conteo.items():
    print(f"{n}: {c}")
