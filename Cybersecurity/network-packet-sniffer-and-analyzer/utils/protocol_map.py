"""Protocol detection for offline Scapy packet objects."""
from scapy.layers.dhcp import DHCP
from scapy.layers.dns import DNS
from scapy.layers.inet import ICMP, IP, TCP, UDP
from scapy.layers.l2 import ARP
from scapy.layers.llmnr import LLMNRQuery, LLMNRResponse
from scapy.layers.netbios import NBNSQueryRequest, NBNSQueryResponse
from scapy.layers.snmp import SNMP
from scapy.packet import Raw

from .packet_handlers import (handle_arp, handle_icmp, handle_tcp, handle_udp,
                              handle_dns, handle_dhcp, handle_http, handle_snmp,
                              handle_llmnr, handle_netbios)

protocol_handlers = {
    "ARP": handle_arp, "ICMP": handle_icmp, "TCP": handle_tcp, "UDP": handle_udp,
    "DNS": handle_dns, "DHCP": handle_dhcp, "HTTP": handle_http, "SNMP": handle_snmp,
    "LLMNR": handle_llmnr, "NetBIOS": handle_netbios,
}


def packet_matches(packet, protocol: str) -> bool:
    checks = {
        "ARP": lambda: packet.haslayer(ARP),
        "ICMP": lambda: packet.haslayer(ICMP),
        "TCP": lambda: packet.haslayer(TCP),
        "UDP": lambda: packet.haslayer(UDP),
        "DNS": lambda: packet.haslayer(DNS),
        "DHCP": lambda: packet.haslayer(DHCP),
        "SNMP": lambda: packet.haslayer(SNMP),
        "LLMNR": lambda: packet.haslayer(LLMNRQuery) or packet.haslayer(LLMNRResponse),
        "NetBIOS": lambda: packet.haslayer(NBNSQueryRequest) or packet.haslayer(NBNSQueryResponse),
        "HTTP": lambda: packet.haslayer(Raw) and packet.haslayer(TCP) and (
            packet[TCP].dport in {80, 8080} or packet[TCP].sport in {80, 8080}
        ),
    }
    return checks[protocol]()


def identify_protocol(packet) -> str:
    for name in ("DHCP", "DNS", "LLMNR", "NetBIOS", "SNMP", "ARP", "ICMP", "TCP", "UDP"):
        if packet_matches(packet, name):
            return name
    return "OTHER" if packet.haslayer(IP) else "UNKNOWN"
