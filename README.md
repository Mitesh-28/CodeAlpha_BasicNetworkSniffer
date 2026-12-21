\# CodeAlpha Basic Network Sniffer



\## Project Overview

This project is a Python-based network packet analyzer developed as part of the CodeAlpha Cyber Security Internship.



It uses the Scapy library to read and analyze packets from PCAP files.



\## Features

\- Reads PCAP files.

\- Displays source IP addresses.

\- Displays destination IP addresses.

\- Identifies TCP, UDP and ICMP protocols.

\- Displays packet timestamps.

\- Displays packet sizes.

\- Generates protocol statistics.

\- Provides a summary report.



\## Technologies Used

\- Python

\- Scapy

\- Collections

\- Datetime



\## Installation



Install Python, then install Scapy:



```bash

python -m pip install scapy

```



\## How to Run



Generate sample packets:



```bash

python create\_sample.py

```



Run the analyzer:



```bash

python network\_sniffer.py

```



Enter:



```text

sample.pcap

```



\## Project Structure



\- `network\_sniffer.py` – Main packet analyzer.

\- `create\_sample.py` – Generates sample PCAP packets.

\- `sample.pcap` – Sample packet capture file.



\## Disclaimer

This project is intended for educational purposes and authorized packet analysis only.

