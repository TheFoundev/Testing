import json
from pathlib import Path
p=Path(r'C:\Foundev\New-foundev-Projects-Cyber-Web-Devops-Mobile-main\Cybersecurity & Ethical Hacking\intrusion-detection-from-auth-logs\project-metadata.json')
m=json.loads(p.read_text(encoding='utf-8-sig'));m['stack']='Python; Flask; regular expressions; HTML/CSS/JavaScript; Docker';m['goal']='Parse local authentication logs, extract source IPs, flag failed logins and sensitive-path references, aggregate repeated failures, and serve a small dashboard/API.';m['entry']='api/app.py';p.write_text(json.dumps(m,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
