from scapy.all import sniff
from modules.packet_analyzer import analyse_packet

def show_packet(packet):
    details = analyse_packet(packet)
    if details:
        print("-" * 40)
        for key, value in details.items():
            print(f"{key}: {value}")

print("Capturing 20 packets... Press Ctrl+C to stop.")
sniff(filter="ip or ip6", prn=show_packet, store=False, count=20)
print("Capture finished.")