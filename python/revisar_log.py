def es_error(linea):
    return "error" in linea.lower()

lista_log = ["Error Al iniciar", "Trabajo exitoso", "Proceso completado", "ERROR en la carga", "Error en el sistema"]
errores = 0
for log in lista_log:
    if es_error(log):
        print(f"ALERTA {log}")
        errores += 1

print(f"Total de errores: {errores}")

