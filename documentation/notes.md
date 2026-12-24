# How it works
1. main.py captures packets using Scapy.
2. modules/packet_analyzer.py reads each packet.
3. The program shows the IP version, addresses, protocol, ports and size.
4. test_analyzer.py checks the analyser with a sample packet.

## Limitations
It only shows TCP and UDP by name. Everything else appears as Other.
