
from scapy.all import Ether, IP, TCP, UDP, wrpcap

packets = [
    Ether()/IP(src="192.168.1.10", dst="192.168.1.1")/TCP(dport=80),
    Ether()/IP(src="192.168.1.20", dst="8.8.8.8")/UDP(dport=53)
]

wrpcap("sample.pcap", packets)

print("Sample PCAP file created successfully!")
