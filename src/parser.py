import csv

def leer_eventos(ruta):
    eventos = []
    
    with open(ruta, "r") as archivo:
        lector = csv.DictReader(archivo)
        
        for fila in lector:
            eventos.append(fila)

    return eventos