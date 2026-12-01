def es_error(linea):
    return "error" in linea.lower()

with open("servidor.log") as archivo:
    total_errores = 0
    for linea in archivo:
        if es_error(linea):
            print(f"ALERTA: {linea.strip()}")
            total_errores +=1
print(f"total de errores {total_errores}")

