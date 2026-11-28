def es_error(linea):
    if "error" in linea.lower():
        return True
    else:
        return False
linea_1 = "Error: La memoria esta llena"
linea_2 = "Servicio reiniciado"
if es_error(linea_1):
    print(F"ALERTA: {linea_1}")
else:
    print(f"OK: {linea_1}")
if es_error(linea_2):
    print(f"ALERTA: {linea_2}")
else:
    print(f"OK: {linea_2}")

