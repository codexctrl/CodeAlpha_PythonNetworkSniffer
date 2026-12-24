from scapy.all import IP, TCP
from modules.packet_analyzer import analyse_packet

packet = IP(src="192.168.1.10", dst="192.168.1.20") / TCP(sport=50000, dport=443)
print(analyse_packet(packet))
