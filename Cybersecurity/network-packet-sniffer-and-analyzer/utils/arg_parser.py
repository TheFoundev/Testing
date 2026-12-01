import argparse

def positive_count(value):
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("count must be at least 1")
    return number


def parse_arguments(argv=None):
    """
    Parses command line arguments for the packet sniffer tool.
    Returns: argparse.Namespace: An object containing the parsed arguments.
    """
    parser = argparse.ArgumentParser(description='Packet Sniffer Tool')
    parser.add_argument('-f', '--file', required=True, help='Path to the .pcap file to analyze')
    parser.add_argument('-p', '--protocol',
                        choices=['ARP', 'ICMP', 'TCP', 'UDP', 'DNS', 'DHCP', 'HTTP', 'SNMP', 'LLMNR', 'NetBIOS'],
                        help='Filter by specific protocol')
    parser.add_argument('-c', '--count', type=positive_count, help='Maximum matching packets to analyze')
    parser.add_argument('-w', '--write', help='Path to the .pcap file to write')

    return parser.parse_args(argv)

