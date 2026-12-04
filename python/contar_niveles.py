conteo = {"INFO" : 0, "WARNING": 0, "ERROR" : 0}
with open("servidor.log") as archivo:
    for linea in archivo:
        nivel = linea.split()[2]
        conteo[nivel] +=1

for c,d in conteo.items():
    print(f"{c}:  {d}")
