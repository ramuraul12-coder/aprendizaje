def con_print(linea):
    print("error" in linea.lower())

def con_return(linea):
    return "error" in linea.lower()

a = con_print("Error: disco lleno")
b = con_return("Error: disco lleno")

print(f"a vale: {a}")
print(f"b vale: {b}")
