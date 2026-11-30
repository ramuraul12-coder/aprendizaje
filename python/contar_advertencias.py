def es_advertencia(linea):
    return "warning" in linea.lower()

palabras = ["warning", "Aceptado", "WARNING", "Inicio exitoso", "Paso completado"]
total_advertencias = 0
for p in palabras:
    if es_advertencia(p):
        print(f"AVISO {p}")
        total_advertencias += 1

print(f"Total de advertencias: {total_advertencias}")

