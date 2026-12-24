
from scapy.all import IP, IPv6, TCP, UDP

def analyse_packet(packet):

    details = {}

    # Identify IP version and extract addresses
    if IP in packet:
        details["IP Version"] = "IPv4"
        details["Source IP"] = packet[IP].src
        details["Destination IP"] = packet[IP].dst

    elif IPv6 in packet:
        details["IP Version"] = "IPv6"
        details["Source IP"] = packet[IPv6].src
        details["Destination IP"] = packet[IPv6].dst

    else:
        return None

    # Identify transport protocol
    if TCP in packet:
        details["Protocol"] = "TCP"
        details["Source Port"] = packet[TCP].sport
        details["Destination Port"] = packet[TCP].dport

    elif UDP in packet:
        details["Protocol"] = "UDP"
        details["Source Port"] = packet[UDP].sport
        details["Destination Port"] = packet[UDP].dport

    else:
        details["Protocol"] = "Other"
        details["Source Port"] = "N/A"
        details["Destination Port"] = "N/A"

    # Calculate packet size
    details["Packet Size"] = len(packet)

    return details
