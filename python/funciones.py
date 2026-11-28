def es_error(linea):
    return "error" in linea.lower()

resultado = es_error("2026-11-27 Error: disco lleno")
print(resultado)

print(es_error("2026-11-27 Backup completado"))


