from src.network_packets import describe_packet


def test_packet_description_contains_required_metadata_fields():
    # Keep the test independent from Scapy and from live network traffic.
    class FakePacket:
        def __len__(self):
            return 64

        def __contains__(self, _item):
            return False

        def lastlayer(self):
            class Layer:
                name = "ARP"
            return Layer()

    description = describe_packet(FakePacket())
    assert "Source:" in description
    assert "Destination:" in description
    assert "Protocol:" in description
    assert "Size: 64 bytes" in description
