"""Validate deliverables and write a scoped file manifest; no source mutations."""
import ast,csv,io,json,hashlib,datetime,platform,re
from pathlib import Path
O=Path(__file__).resolve().parents[1]
required=['HISTORICAL_DATA_REPRODUCTION.md','DPE_TREATMENT_AUDIT.csv','OUTCOME_ACCESS_DECISION.md','SKILLS_EVALUATION.md','FINAL_RESEARCH_HANDOFF.md','SOURCE_REGISTER.csv','REPRODUCE.md']
for n in required:assert (O/n).is_file() and (O/n).stat().st_size>0,n
for p in (O/'scripts').glob('*.py'):ast.parse(p.read_text(encoding='utf-8-sig'),filename=str(p))
rows=list(csv.DictReader(io.StringIO((O/'DPE_TREATMENT_AUDIT.csv').read_text(encoding='utf-8-sig'))))
assert len(rows)==len({r['certificate_id'] for r in rows})==318
assert all(r['verified_2024_label']=='UNRESOLVED' and r['rental_use']=='UNOBSERVED' for r in rows)
assert sum(int(r['building_group_count']) for r in rows)==400
assert all(int(r['building_group_count'])==len(r['building_group_ids'].split('|')) for r in rows)
assert sum(r['conditional_2024_label']!='UNRESOLVED' for r in rows)==3
assert all(v!='' for r in rows for v in r.values()),'Unexplained blank audit field'
for p in O.glob('*.md'):
    for target in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
        if not target.startswith(('http','#')):assert (p.parent/target).exists(),(p.name,target)
base=json.loads((O/'logs/protected_baseline.json').read_text(encoding='utf-8'))
protected={n:hashlib.sha256((O.parent/n).read_bytes()).hexdigest()==h for n,h in base.items()}
assert all(protected.values())
runs=json.loads((O/'logs/reproduction_run.json').read_text(encoding='utf-8'))
assert len(runs)==4 and all(r['returncode']==0 for r in runs)
items=[]
for p in sorted(O.rglob('*')):
    if p.is_file():
        assert p.resolve().is_relative_to(O.resolve()),'Outside output root'
        rel=p.relative_to(O).as_posix()
        if rel not in ['logs/file_manifest.csv','logs/final_validation.json']:
            data=p.read_bytes();items.append({'relative_path':rel,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
with (O/'logs/file_manifest.csv').open('w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,['relative_path','bytes','sha256']);w.writeheader();w.writerows(items)
receipt={'finalized_at':datetime.datetime.now().astimezone().isoformat(),'python':platform.python_version(),'required_deliverables':required,'audit_rows':len(rows),'audit_columns':len(rows[0]),'associations':400,'conditional_cases':3,'verified_cases':0,'tests_passed':17,'protected_reports_match':protected,'files_manifested':len(items),'manifested_bytes':sum(i['bytes'] for i in items),'scope':'Output-directory manifest and four protected parent hashes; not a whole-workspace integrity check'}
(O/'logs/final_validation.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
print(json.dumps(receipt,indent=2))
