"""
Basic Network Sniffer
Captures a small number of IP packet headers on a network you are
authorized to monitor. It displays metadata only; it does not print
packet payloads or collect passwords/messages.
"""

from scapy.all import sniff, IP


def analyze_packet(packet):
    """Display basic metadata for an IPv4 packet."""
    if IP not in packet:
        return

    ip_layer = packet[IP]
    source = ip_layer.src
    destination = ip_layer.dst
    packet_length = len(packet)

    protocol_names = {
        1: "ICMP",
        6: "TCP",
        17: "UDP",
    }
    protocol = protocol_names.get(ip_layer.proto, f"Other ({ip_layer.proto})")

    print("-" * 35)
    print(f"Source IP      : {source}")
    print(f"Destination IP : {destination}")
    print(f"Protocol       : {protocol}")
    print(f"Packet Length  : {packet_length} bytes")


def main():
    print("Basic Network Sniffer")
    print("Capturing up to 10 IPv4 packet headers.")
    print("Use only on a network you own or have permission to monitor.")
    print("Press Ctrl+C to stop early.\n")

    try:
        sniff(
            filter="ip",
            prn=analyze_packet,
            count=10,
            store=False
        )
        print("\nCapture finished.")

    except KeyboardInterrupt:
        print("\nCapture stopped by user.")

    except PermissionError:
        print("\nPermission denied. Run the terminal with the required")
        print("administrator privileges for your operating system.")

    except Exception as error:
        print(f"\nCapture error: {error}")
        print("Check that Scapy and the required packet-capture driver")
        print("(such as Npcap on Windows) are installed.")


if __name__ == "__main__":
    main()
