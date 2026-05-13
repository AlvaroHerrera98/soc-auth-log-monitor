import csv

def exportar_alertas_csv(alertas, ruta_salida):
    with open(ruta_salida, "w", newline="") as archivo:
        writer = csv.DictWriter(
            archivo,
            fieldnames=["tipo", "usuario", "ip", "status", "hora", "fallos"],
            extrasaction="ignore"
        )

        writer.writeheader()

        for alerta in alertas:
            writer.writerow(alerta)