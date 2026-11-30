def contar_vocales(texto):
    total_vocales = 0
    for p in texto:
        if p.lower() in "aeiou":
            total_vocales += 1
    return total_vocales

print(contar_vocales("Hola Mundo"))
print(contar_vocales("PYTHON"))
print(contar_vocales("xyz"))


