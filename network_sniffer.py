
from scapy.all import rdpcap, IP, TCP, UDP, ICMP
from datetime import datetime
from collections import Counter

print("=" * 50)
print("       CODEALPHA NETWORK PACKET ANALYZER")
print("=" * 50)

file_name = input("\nEnter PCAP file path: ")

try:
    packets = rdpcap(file_name)

    protocol_count = Counter()

    print("\n========== PACKET DETAILS ==========\n")

    for packet in packets:

        if IP in packet:

            source = packet[IP].src
            destination = packet[IP].dst

            if TCP in packet:
                protocol = "TCP"
            elif UDP in packet:
                protocol = "UDP"
            elif ICMP in packet:
                protocol = "ICMP"
            else:
                protocol = "OTHER"

            protocol_count[protocol] += 1

            timestamp = datetime.fromtimestamp(
                float(packet.time)
            )

            print("------------------------------------")
            print("Timestamp:", timestamp)
            print("Source IP:", source)
            print("Destination IP:", destination)
            print("Protocol:", protocol)
            print("Packet Size:", len(packet), "bytes")

    print("\n========== SUMMARY REPORT ==========")

    print("Total IP Packets:", sum(protocol_count.values()))
    print("TCP Packets:", protocol_count["TCP"])
    print("UDP Packets:", protocol_count["UDP"])
    print("ICMP Packets:", protocol_count["ICMP"])
    print("Other Packets:", protocol_count["OTHER"])

    print("\nAnalysis completed successfully!")

except FileNotFoundError:
    print("Error: PCAP file not found!")

except Exception as error:
    print("Error:", error)
