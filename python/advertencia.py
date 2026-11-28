def es_advertencia(linea):
     return "warning" in linea.lower()

texto_1 = "WARNING peligro de ejecucion"
texto_2 = "Archivo procesado"

print(es_advertencia(texto_1))
print(es_advertencia(texto_2))



