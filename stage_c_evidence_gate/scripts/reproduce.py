"""No network, no project-code imports, no dependencies beyond Python stdlib."""
from pathlib import Path
import subprocess,sys,json,datetime
O=Path(__file__).resolve().parents[1]
commands=[['parse_legal_table.py'],['reproduce_cohort.py'],['audit.py'],['test_audit.py']]
records=[]
for args in commands:
    cmd=[sys.executable,'-B',str(O/'scripts'/args[0]),*args[1:]]
    r=subprocess.run(cmd,cwd=O,text=True,encoding='utf-8',errors='replace',capture_output=True)
    records.append({'command':cmd,'cwd':str(O),'completed_at':datetime.datetime.now().astimezone().isoformat(),'returncode':r.returncode,'stdout':r.stdout,'stderr':r.stderr})
    print(args[0],r.returncode)
    if r.returncode:break
(O/'logs/reproduction_run.json').write_text(json.dumps(records,indent=2,ensure_ascii=False),encoding='utf-8')
if any(r['returncode'] for r in records):sys.exit(1)
print('Offline reconstruction and tests passed. See logs/reproduction_run.json.')
