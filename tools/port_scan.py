import socket
from urllib.parse import urlparse

COMMON_PORTS = [80, 443, 22]

def scan_ports(url):
    host = urlparse(url).hostname
    open_ports = []

    for port in COMMON_PORTS:
        try:
            s = socket.socket()
            s.settimeout(1)
            s.connect((host, port))
            open_ports.append(port)
            s.close()
        except:
            pass

    return open_ports
