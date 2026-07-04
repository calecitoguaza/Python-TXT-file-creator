import os

ruta_escritorio = "/Users/IMAC/Desktop/Archivos/archivo_nuevo.txt"

# Crea y escribe en el archivo
with open(ruta_escritorio, "w") as archivo:
    archivo.write("Holis")

print("Archivo guardado con éxito. Búscalo en tu Finder.")
