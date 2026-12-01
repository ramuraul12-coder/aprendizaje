def contar_espacios(texto):
    espacios = 0
    for p in texto:
        if " " in p:
            espacios += 1
    return espacios

print(contar_espacios("Hola Mundo"))
print(contar_espacios("Servidor 01 en linea"))
print(contar_espacios("python"))

