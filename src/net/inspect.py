from scapy.all import *

def inspect_packages(package):
    if IP in package:
        ip = package[IP]
        print(f"Origem: {ip.src}")
        print(f"Destino: {ip.dst}")
        print(f"Protocolo: {ip.proto}")

# Captura 1 pacote IP da interface padrão
sniff(filter="ip", prn=inspect_packages, count=1)
