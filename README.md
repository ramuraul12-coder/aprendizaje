# Aprendizaje

Repositorio de mi ruta de estudio en tecnologia, con enfoque en Cloud Computing. Aqui guardo mis ejercicios y proyectos de Linux, Git y Python.

## Proyecto destacado: Analizador de logs

Scripts en Python que leen los registros (logs) de un servidor y cuentan lo que paso en el. Esto sirve para identificar rapidamente que esta ocurriendo en un servidor: si todo funciona bien o si hay errores que atender.

- `contar_niveles.py`: lee el archivo `servidor.log` y cuenta cuantas lineas hay de cada nivel (INFO, WARNING, ERROR).
- `contar_codigos_v2.py`: cuenta los codigos HTTP de un servidor web (200, 404, 500...). El diccionario se arma solo con los codigos que aparecen.

### Tecnologias
- Python (diccionarios, lectura de archivos)
- Git y GitHub
- Git Bash (terminal)

### Como usarlo
```
cd python
python contar_niveles.py
python contar_codigos_v2.py
```

### Que sigue
- Manejo de errores, para que el programa no se detenga si el archivo no existe
- Leer los codigos HTTP desde un archivo de log de acceso
- Encontrar las IP que hacen mas peticiones
- Generar un reporte automatico y guardar los resultados en SQLite

## Temas que he estudiado
- Linux: terminal, archivos y carpetas, nano
- Git: control de versiones, commits, GitHub y .gitignore
- Python: strings, f-strings, if/else, funciones, listas, ciclos for, diccionarios, lectura de archivos y .split()

 
