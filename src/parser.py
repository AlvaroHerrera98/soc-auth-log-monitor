import csv

def leer_eventos(ruta):
    eventos = []

    try:
        with open(ruta, "r") as archivo:
            lector = csv.DictReader(archivo)

            for fila in lector:
                eventos.append(fila)

    except FileNotFoundError:
        print("[ERROR] File not found")
        return []

    return eventos