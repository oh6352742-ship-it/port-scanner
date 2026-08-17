import socket

ip = "45.33.32.156"
puerto = 80

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.settimeout(2)
resultado = sock.connect_ex((ip, puerto))

if resultado == 0:
    print(f"El puerto {puerto} esta ABIERTO en {ip}")
else:
    print(f"El puerto {puerto} esta CERRADO")

sock.close()

