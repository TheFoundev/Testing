import json
from pathlib import Path
p=Path(r'C:\Foundev\New-foundev-Projects-Cyber-Web-Devops-Mobile-main\Cybersecurity & Ethical Hacking\network-packet-sniffer-and-analyzer\project-metadata.json')
m=json.loads(p.read_text(encoding='utf-8-sig'));m['stack']='Python; Scapy; argparse; Colorama; PyFiglet';m['goal']='Inspect authorized PCAP files offline, filter supported protocols, summarize observed packet metadata, and export the selected packet subset.';m['entry']='app/trafficwatch.py';p.write_text(json.dumps(m,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
