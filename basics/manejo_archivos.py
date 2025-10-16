with open("notas.txt", "w") as archivo:
    archivo.write("Este es un archivo creado con Python 2222.\n")

with open("notas.txt", "r") as archivo:
    contenido = archivo.read()
    print("Contenido del archivo:\n", contenido)
