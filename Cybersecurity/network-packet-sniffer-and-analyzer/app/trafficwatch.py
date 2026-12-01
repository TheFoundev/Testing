"""Offline PCAP inspection; does not open capture interfaces."""
import argparse
from collections import Counter
import logging
from pathlib import Path
from scapy.all import rdpcap, wrpcap
from scapy.layers.inet import IP
from core.trafficWatchfiglet import trafficwatchfiglet
from utils.arg_parser import parse_arguments
from utils.custom_logger import setup_logging
from utils.protocol_map import identify_protocol, packet_matches, protocol_handlers
from utils.packet_utils import print_packet_details

setup_logging()


def select_packets(packets, protocol_filter=None, packet_count=None):
    """Return only packets matching the protocol, then apply the result limit."""
    selected = [packet for packet in packets if protocol_filter is None or packet_matches(packet, protocol_filter)]
    return selected if packet_count is None else selected[:packet_count]


def summarize_packets(packets):
    protocols = Counter()
    sources = Counter()
    destinations = Counter()
    total_bytes = 0
    for packet in packets:
        protocols[identify_protocol(packet)] += 1
        total_bytes += len(packet)
        if packet.haslayer(IP):
            sources[packet[IP].src] += 1
            destinations[packet[IP].dst] += 1
    return {
        "packet_count": len(packets), "bytes": total_bytes,
        "protocols": dict(protocols.most_common()),
        "top_sources": dict(sources.most_common(5)),
        "top_destinations": dict(destinations.most_common(5)),
    }


def analyze_packets(packets, protocol_filter=None, packet_count=None):
    selected = select_packets(packets, protocol_filter, packet_count)
    logging.info("%s", trafficwatchfiglet())
    for packet in selected:
        name = identify_protocol(packet)
        handler = protocol_handlers.get(name)
        if handler:
            handler(packet)
        else:
            print_packet_details(name, {"Length": len(packet), "Summary": packet.summary()})
    summary = summarize_packets(selected)
    logging.info("Analysis summary: %s", summary)
    return selected, summary


def positive_count(value):
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("count must be at least 1")
    return number


def main(argv=None):
    args = parse_arguments(argv)
    source = Path(args.file).resolve()
    if not source.is_file():
        raise SystemExit(f"PCAP file does not exist: {source}")
    destination = Path(args.write).resolve() if args.write else None
    if destination and destination == source:
        raise SystemExit("output PCAP must not overwrite the input file")
    try:
        packets = rdpcap(str(source))
    except Exception as exc:
        raise SystemExit(f"Unable to read PCAP: {exc}") from exc
    selected, summary = analyze_packets(packets, args.protocol, args.count)
    logging.info("Processed %d of %d packets: %s", len(selected), len(packets), summary)
    if destination:
        destination.parent.mkdir(parents=True, exist_ok=True)
        try:
            wrpcap(str(destination), selected)
        except Exception as exc:
            raise SystemExit(f"Unable to write selected packet subset: {exc}") from exc
        logging.info("Saved selected packets to %s", destination)
    return summary


if __name__ == "__main__":
    main()

