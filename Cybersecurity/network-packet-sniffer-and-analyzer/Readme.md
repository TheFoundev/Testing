# TrafficWatch — offline packet analysis mini-project

TrafficWatch reads an existing PCAP file with Scapy, optionally filters by protocol, logs packet details, prints summary counts/top IPs, and can export only the selected subset. It does **not** capture live traffic or open a network interface.

## Scope and safe use

Analyze only PCAP files you own or are authorized to inspect. Captures may contain credentials, cookies, personal data, DNS lookups, and internal addresses; keep them private. The included `example.pcap` is the demonstration input. This is a learning analyzer, not an IDS and not a vulnerability scanner.

## Requirements and setup

Python 3.10+, Scapy, Colorama, and PyFiglet are listed in `requirements.txt`.

```sh
python -m venv .venv
# activate the environment
pip install -r requirements.txt
python app/trafficwatch.py --help
```

## Demonstration

```sh
python app/trafficwatch.py --file example.pcap
python app/trafficwatch.py --file example.pcap --protocol TCP --count 10
python app/trafficwatch.py --file example.pcap --protocol DNS --write output/dns-only.pcap
```

The packet count applies after protocol filtering. When `--write` is used, only the selected packets (including the count limit) are written. The input and output paths cannot be the same. No packet content is uploaded.

## Architecture

- `utils/arg_parser.py` validates CLI arguments.
- `utils/protocol_map.py` maps supported protocol labels to Scapy layer checks and detail handlers.
- `utils/packet_handlers.py` extracts protocol-specific fields for logging.
- `app/trafficwatch.py` loads the PCAP, applies filtering/limits, summarizes, and exports.

Summary output includes packet and byte counts, protocol counts, and top source/destination IPs for packets with an IP layer. Unsupported packets are still included in the overall count as `OTHER` or `UNKNOWN`.

## Tests

Run `python -m unittest discover -s tests -v` after installing requirements. The tests build in-memory Scapy packets and temporary PCAPs; they do not capture live traffic. Scapy must be installed for packet tests.

## Limitations

The HTTP heuristic selects TCP payload packets on ports 80/8080 and may not identify HTTP on other ports or encrypted HTTPS content. Protocol identification is based on Scapy layers, not deep protocol validation. This tool does not identify attacks or declare a capture safe. It has no graphical or interactive inspection mode.
