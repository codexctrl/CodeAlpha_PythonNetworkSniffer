from scapy.all import IP, TCP, UDP

# Create an example IPv4 packet
packet = IP(
    src="192.168.1.10",
    dst="192.168.1.20"
) / TCP(
    sport=50000,
    dport=443
)

# Display packet structure
packet.show()

# Display selected information
print("Source IP:", packet[IP].src)
print("Destination IP:", packet[IP].dst)
print("Protocol:", packet[IP].proto)
print("Source Port:", packet[TCP].sport)
print("Destination Port:", packet[TCP].dport)