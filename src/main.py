import argparse
from parser import leer_eventos
from reports import exportar_alertas_csv
from detections import filtrar_fallidos, contar_intentos_por_ip, clasificar_riesgo, agrupar_por_usuario_ip, detectar_success_despues_fallos, detectar_ips_externas, detectar_fuera_de_horario


def main():

    parser = argparse.ArgumentParser(
        description="SOC Authentication Log Monitor"
    )

    parser.add_argument(
        "--file",
        required=True,
        help="Path to authentication log CSV file"
    )

    args = parser.parse_args()

    ruta = args.file

    # 1. leer eventos
    eventos = leer_eventos(ruta)

    grupos = agrupar_por_usuario_ip(eventos)

    alertas_success  = detectar_success_despues_fallos(grupos)

    # 2. filtrar fallidos
    fallidos = filtrar_fallidos(eventos)

    conteo = contar_intentos_por_ip(fallidos)

    print("\nIntentos por IP:")
    for ip, cantidad in conteo.items():
        print(ip, "->", cantidad)

    alertas_externas = detectar_ips_externas(eventos)

    print("\nAlertas de IP externa:")
    for alerta in alertas_externas:
        print(alerta)

    alertas = clasificar_riesgo(conteo)

    print("\nAlertas:")
    for alerta in alertas:
        print(alerta["ip"], "→", alerta["intentos"], "intentos →", alerta["nivel"])

    alertas_horario = detectar_fuera_de_horario(eventos)

    print("\nAlertas fuera de horario:")
    for alerta in alertas_horario:
        print(alerta)

    print("\nAlertas de comportamiento sospechoso:")
    for alerta in alertas_success:
        print(alerta)

    todas_alertas = (
        alertas_externas +
        alertas_horario +
        alertas_success
    )

    exportar_alertas_csv(
        todas_alertas,
        "reports/alertas.csv"
    )
    # 3. imprimir resultados
    #print("Eventos Fallidos:")
    #for evento in fallidos:
    #    print(evento)


if __name__ == "__main__":
    main()