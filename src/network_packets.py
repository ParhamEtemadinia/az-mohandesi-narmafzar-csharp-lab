"""Display metadata for 100 packets captured from a selected local interface.

Only packet headers are displayed. Payload contents are never printed or saved.
"""
from __future__ import annotations


def list_interfaces() -> list[tuple[str, str, str]]:
    """Return interface name, IPv4 address, and MAC address using Scapy."""
    try:
        from scapy.all import get_if_addr, get_if_hwaddr, get_if_list
    except ImportError as exc:
        raise RuntimeError(
            "Scapy nasb nashode ast. Ejra konid: python -m pip install -e '.[network]'"
        ) from exc

    interfaces = []
    for name in get_if_list():
        try:
            ip_address = get_if_addr(name)
            mac_address = get_if_hwaddr(name)
        except OSError:
            ip_address, mac_address = "Dar dastres nist", "Dar dastres nist"
        interfaces.append((name, ip_address, mac_address))
    return interfaces


def describe_packet(packet) -> str:
    """Format safe packet metadata without exposing packet payload."""
    from scapy.layers.inet import ICMP, IP, TCP, UDP
    from scapy.layers.inet6 import IPv6

    if IP in packet:
        source = packet[IP].src
        destination = packet[IP].dst
    elif IPv6 in packet:
        source = packet[IPv6].src
        destination = packet[IPv6].dst
    else:
        source = destination = "Gheyr-e IP"

    if TCP in packet:
        protocol = "TCP"
        source_port, destination_port = packet[TCP].sport, packet[TCP].dport
    elif UDP in packet:
        protocol = "UDP"
        source_port, destination_port = packet[UDP].sport, packet[UDP].dport
    elif ICMP in packet:
        protocol = "ICMP"
        source_port = destination_port = None
    else:
        protocol = packet.lastlayer().name
        source_port = destination_port = None

    ports = (
        f"{source_port} -> {destination_port}"
        if source_port is not None else "N/A"
    )
    return (
        f"Mabda: {source} | Maghsad: {destination} | "
        f"Gharardad-e ertebati: {protocol} | Port-ha: {ports} | Andaze: {len(packet)} byte"
    )


def capture_packets(interface: str, packet_count: int = 100) -> None:
    """Capture a limited number of packets and print metadata only."""
    from scapy.all import sniff

    print(
        f"\nDar hale zakhire-ye etela'at-e {packet_count} packet rooye {interface}. "
        "Only header metadata will be displayed."
    )
    print("Baraye motavaqef kardan Ctrl+C ra bezanid. Faghat az interface-i estefade konid ke ejaze-ye barrasi-ye an ra darid.\n")
    sniff(
        iface=interface,
        count=packet_count,
        prn=lambda packet: print(describe_packet(packet)),
        store=False,
    )


def run() -> None:
    interfaces = list_interfaces()
    if not interfaces:
        print("Hich interface-ye shabake-i peyda nashod.")
        return

    print("=== Interface-haye Mojood-e Shabake ===")
    for index, (name, ip_address, mac_address) in enumerate(interfaces, start=1):
        print(f"{index}) {name} | IPv4: {ip_address} | MAC: {mac_address}")

    try:
        choice = int(input("\nShomare-ye interface ra entekhab konid: ").strip())
        if not 1 <= choice <= len(interfaces):
            raise ValueError
    except ValueError:
        print("Entekhab-e interface namotabar ast.")
        return

    selected = interfaces[choice - 1][0]
    try:
        capture_packets(selected, 100)
    except PermissionError:
        print("Dastresi rad shod. Terminal ra ba mojavez-haye lazem ejra konid.")
    except KeyboardInterrupt:
        print("\nZakhire ba darkhast-e karbar motavaqef shod.")
    except OSError as error:
        print(f"Zakhire namovafagh bood: {error}")


if __name__ == "__main__":
    run()
