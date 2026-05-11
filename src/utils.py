import ipaddress

def es_ip_interna(ip):
    dirreccion = ipaddress.ip_address(ip)

    return dirreccion.is_private