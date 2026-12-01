from pathlib import Path
p=Path(r'C:\Foundev\New-foundev-Projects-Cyber-Web-Devops-Mobile-main\Cybersecurity & Ethical Hacking\wi-fi-security-auditor-lab')
# Fix all defaults to files that actually live in this project.
for name in ['lab_config.py','session_manager.py','command_reference.py']:
 f=p/name;s=f.read_text(encoding='utf-8')
 s=s.replace("Path(__file__).resolve().parent.parent", "Path(__file__).resolve().parent")
 if name=='lab_config.py':s=s.replace("PROJECT_ROOT / 'config' / 'lab_config.json'","PROJECT_ROOT / 'lab_config.json'")
 if name=='command_reference.py':s=s.replace("PROJECT_ROOT / 'data' / 'command_reference_db.json'","PROJECT_ROOT / 'command_reference_db.json'")
 f.write_text(s,encoding='utf-8')
# Correct test imports to the flat package layout actually in the repository.
f=p/'test_framework.py';s=f.read_text(encoding='utf-8');s=s.replace("sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))\n\nfrom modules.","sys.path.insert(0, os.path.dirname(__file__))\n\nfrom ")
s=s.replace('from modules.interface_info','from interface_info').replace('from modules.lab_config','from lab_config').replace('from modules.session_manager','from session_manager').replace('from modules.command_reference','from command_reference').replace('from modules.result_analyzer','from result_analyzer').replace('from modules.report_generator','from report_generator').replace('from modules.help_system','from help_system').replace('from modules.dependency_checker','from dependency_checker')
f.write_text(s,encoding='utf-8')
# Session folders use unique IDs and note names cannot traverse out of the notes directory.
f=p/'session_manager.py';s=f.read_text(encoding='utf-8');s=s.replace('from datetime import datetime','from datetime import datetime\nfrom uuid import uuid4\nimport re')
s=s.replace("timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')\n        session_id = f\"{session_name}_{timestamp}\"", "timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')\n        safe_name = re.sub(r'[^A-Za-z0-9_-]+', '-', session_name).strip('-') or 'lab_session'\n        session_id = f\"{safe_name}_{timestamp}_{uuid4().hex[:8]}\"")
s=s.replace("filename = f\"{note_title.replace(' ', '_').lower()}.txt\"", "safe_title = re.sub(r'[^A-Za-z0-9_-]+', '_', note_title).strip('_').lower()[:80] or 'note'\n        filename = f\"{safe_title}_{uuid4().hex[:8]}.txt\"")
f.write_text(s,encoding='utf-8')
# Make help claims match the checked-in command data (no absent lecture transcripts implied).
f=p/'help_system.py';s=f.read_text(encoding='utf-8').replace('Searches and displays the 43 exact course commands extracted from the 28 course transcripts with arguments, prerequisites, and source lectures.','Searches the command records currently stored in command_reference_db.json. Entries are reference text only; the framework never executes them.')
f.write_text(s,encoding='utf-8')
