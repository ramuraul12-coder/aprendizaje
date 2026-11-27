linea = "2026-11-27 16:05 Backup completado"
if "error" in linea.lower():
	print(f"ALERTA: {linea}")
else:
	print(f"Todo en orden.")

