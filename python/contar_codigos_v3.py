nombre = "acceso.log"
conteo = {}
try:
    with open(nombre) as archivo:
        for linea in archivo:
            codigo = linea.split()[3]
            if codigo not in conteo:
                conteo[codigo] = 0
            conteo[codigo] +=1
except FileNotFoundError:
    print(f"No encontre el archivo {nombre}")
for c,d in conteo.items():
    print(f"Codigo: {c}: Valor {d}")
