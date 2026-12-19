# Exercise 2 — Network Packet Metadata Viewer

## Goal
List local network interfaces, let the user select one, and display metadata for up to 100 captured packets.

## Privacy and authorization
Run this only on a device and network interface you own or are explicitly authorized to inspect. The program displays header metadata only (IP addresses, protocol, available TCP/UDP ports, and packet size). It does not print, save, or decode application payload contents.

## Install
Python 3.11+ is required. Install the optional Scapy dependency:

```bash
python -m pip install -e ".[network]"
```

## Run
Open a terminal with the packet-capture permissions required by your operating system, then run:

```bash
python src/network_packets.py
```

Select an interface from the displayed list. The program stops after 100 packets or when the user presses Ctrl+C.

## Files
- `src/network_packets.py`: interface selection and metadata-only capture.
- `tests/test_network_packets.py`: formatting test using a fake packet; it does not capture live traffic.

## Notes
Packet capture may require Administrator/root privileges or platform-specific capture permissions. If Scapy or its capture backend is unavailable, install the dependency and follow the operating system's packet-capture setup instructions. Never select an interface without authorization.
