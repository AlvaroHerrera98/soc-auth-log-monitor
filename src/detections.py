from utils import es_ip_interna

def filtrar_fallidos(eventos):
    resultado = []

    for evento in eventos:
        if evento["status"] == "failed":
            resultado.append(evento)

    return resultado

def contar_intentos_por_ip(eventos):
    conteo = {}

    for evento in eventos:
        ip = evento["source_ip"]
    
        if ip in conteo:
            conteo[ip] += 1
        else:
            conteo[ip] = 1
    
    return conteo

def clasificar_riesgo(conteo_ips):
    alertas = []

    for ip, intentos in conteo_ips.items():
        if intentos >= 5:
            nivel = "ALTA"
        elif intentos >= 3:
            nivel = "MEDIA"
        else:
            nivel = "BAJA"

        alerta = {
            "ip": ip,
            "intentos": intentos,
            "nivel": nivel
        }

        alertas.append(alerta)

    return alertas

def agrupar_por_usuario_ip(eventos):
    grupos = {}

    for evento in eventos:
        usuario = evento["username"]
        ip = evento["source_ip"]
        clave = (usuario, ip)

        if clave in grupos:
            grupos[clave].append(evento)
        else:
            grupos[clave] = [evento]

    return grupos

def detectar_success_despues_fallos(grupos):
    alertas = []

    for clave, eventos in grupos.items():
        usuario, ip = clave
        fallos_consecutivos = 0

        for evento in eventos:
            status = evento["status"]

            if status == "failed":
                fallos_consecutivos += 1

            elif status == "success":
                if fallos_consecutivos >= 3:
                    alerta = {
                        "usuario": usuario,
                        "ip": ip,
                        "fallos": fallos_consecutivos,
                        "tipo":"SUCCESS_DESPUES_FALLOS"
                    }

                    alertas.append(alerta)
                    
                fallos_consecutivos = 0

    return alertas

def detectar_ips_externas(eventos):

    alertas = []

    for evento in eventos:
        ip = evento["source_ip"]

        if not es_ip_interna(ip):
            alerta = {
                "usuario": evento["username"],
                "ip": ip,
                "status": evento["status"],
                "tipo": "IP_EXTERNA"
            }

            alertas.append(alerta)
    
    return alertas

def detectar_fuera_de_horario(eventos):
    alertas = []

    for evento in eventos:
        timestamp = evento["timestamp"]
        fecha, hora = timestamp.split(" ")
        hora_num = int(hora.split(":")[0])

        if hora_num < 7 or hora_num > 19:
            alerta = {
                "usuario": evento["username"],
                "ip": evento["source_ip"],
                "hora": hora,
                "tipo": "FUERA_DE_HORARIO"
            }

            alertas.append(alerta)
    
    return alertas