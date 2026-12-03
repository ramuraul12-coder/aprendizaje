def es_advertencia(linea):
    return "warning" in linea.lower()

with open("servidor.log") as archivo:
    total_advertencias = 0
    for linea in archivo:
        if es_advertencia(linea):
            print(f"AVISO: {linea.strip()}")
            total_advertencias += 1

print(f"Total de advertencias: {total_advertencias}")
