conteo = {"INFO": 0, "WARNING": 0, "ERROR": 0}
print(conteo)
print(conteo["ERROR"])

conteo["ERROR"] += 1
conteo["ERROR"] += 1
conteo["INFO"] += 1
print(conteo)

print("--- Reporte ---")
for nivel, cantidad in conteo.items():
    print(f"{nivel}: {cantidad}")
