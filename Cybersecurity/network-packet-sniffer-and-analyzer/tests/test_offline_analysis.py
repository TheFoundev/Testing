import tempfile
import unittest
from pathlib import Path

try:
    from scapy.all import Ether, IP, TCP, UDP, DNS, rdpcap, wrpcap
    from app.trafficwatch import analyze_packets, main, select_packets
    SCAPY_AVAILABLE = True
except ImportError:
    SCAPY_AVAILABLE = False


@unittest.skipUnless(SCAPY_AVAILABLE, "Install requirements.txt to run Scapy packet tests")
class OfflinePacketTests(unittest.TestCase):
    def setUp(self):
        self.tcp = Ether()/IP(src="192.0.2.10", dst="198.51.100.4")/TCP(dport=80)
        self.dns = Ether()/IP(src="192.0.2.11", dst="198.51.100.53")/UDP(dport=53)/DNS(rd=1)

    def test_filter_and_count_apply_to_matching_packets(self):
        packets, summary = analyze_packets([self.tcp, self.dns], protocol_filter="DNS", packet_count=1)
        self.assertEqual(len(packets), 1)
        self.assertEqual(summary["protocols"], {"DNS": 1})
        self.assertEqual(summary["top_sources"], {"192.0.2.11": 1})

    def test_export_contains_only_filtered_packets(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp)/"input.pcap"; output = Path(tmp)/"filtered.pcap"
            wrpcap(str(source), [self.tcp, self.dns])
            main(["--file", str(source), "--protocol", "DNS", "--write", str(output)])
            self.assertEqual(len(rdpcap(str(output)),), 1)

    def test_output_cannot_overwrite_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp)/"input.pcap"; wrpcap(str(source), [self.tcp])
            with self.assertRaises(SystemExit):
                main(["--file", str(source), "--write", str(source)])


if __name__ == "__main__":
    unittest.main()
