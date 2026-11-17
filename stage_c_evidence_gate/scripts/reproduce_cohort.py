"""Offline reconstruction and independent SQL cardinality check; stdlib only."""
import csv, io, json, collections, sqlite3, zlib
from pathlib import Path
O=Path(__file__).resolve().parents[1]
def read(name):
    return list(csv.DictReader(io.StringIO((O/'raw'/name).read_text(encoding='utf-8-sig')),delimiter=';'))
rows=read('dpe_logement.csv'); rels=read('relations.csv')
assert zlib.decompress((O/'raw/dpe_logement.deflate').read_bytes(),-15)==(O/'raw/dpe_logement.csv').read_bytes()
small=[r for r in rows if r['arrete_2021']=='1' and r['type_batiment_dpe']=='appartement' and r['surface_habitable_logement'] and 0<float(r['surface_habitable_logement'])<=40]
g=collections.defaultdict(set)
for r in rels:g[r['identifiant_dpe']].add(r['batiment_groupe_id'])
c=collections.Counter(len(g[r['identifiant_dpe']]) for r in small)
stats={'records':len(rows),'columns':len(rows[0]),'unique_ids':len({r['identifiant_dpe'] for r in rows}),'method2021':sum(r['arrete_2021']=='1' for r in rows),'small_apartments':len(small),'group_degree_distribution':dict(c),'distinct_associations':sum(k*v for k,v in c.items()),'relation_rows':len(rels),'relation_columns':list(rels[0]),'cohort_labels':dict(collections.Counter(r['classe_bilan_dpe'] for r in small))}
(O/'derived/cohort_summary.json').write_text(json.dumps(stats,indent=2),encoding='utf-8')
with (O/'derived/cohort_building_associations.csv').open('w',newline='',encoding='utf-8') as f:
    w=csv.writer(f);w.writerow(['certificate_id','building_group_id','candidate_count'])
    for r in small:
        for b in sorted(g[r['identifiant_dpe']]):w.writerow([r['identifiant_dpe'],b,len(g[r['identifiant_dpe']])])
db=sqlite3.connect(':memory:')
db.execute('create table dpe(id text, method text, kind text, area real)')
db.executemany('insert into dpe values (?,?,?,?)',[(r['identifiant_dpe'],r['arrete_2021'],r['type_batiment_dpe'],float(r['surface_habitable_logement']) if r['surface_habitable_logement'] else None) for r in rows])
db.execute('create table relation(id text, building text)')
db.executemany('insert into relation values (?,?)',[(r['identifiant_dpe'],r['batiment_groupe_id']) for r in rels])
sql='''SELECT degree,COUNT(*) FROM (SELECT d.id,COUNT(DISTINCT r.building) degree FROM dpe d LEFT JOIN relation r ON d.id=r.id WHERE d.method='1' AND d.kind='appartement' AND d.area>0 AND d.area<=40 GROUP BY d.id) GROUP BY degree'''
sql_degrees=dict(db.execute(sql));assert sql_degrees==dict(c)
bybuilding=collections.defaultdict(set);byaddress=collections.defaultdict(set)
ids={r['identifiant_dpe'] for r in small}
for r in rels:
    if r['identifiant_dpe'] in ids:
        bybuilding[r['batiment_groupe_id']].add(r['identifiant_dpe'])
        if r['cle_interop_adr']:byaddress[r['cle_interop_adr']].add(r['identifiant_dpe'])
checks={'sql':sql,'sql_degrees':sql_degrees,'cohort_distinct_building_groups':len(bybuilding),'cohort_groups_with_multiple_certificates':sum(len(v)>1 for v in bybuilding.values()),'maximum_cohort_certificates_per_group':max(map(len,bybuilding.values())),'cohort_distinct_nonempty_address_keys':len(byaddress),'cohort_address_keys_with_multiple_certificates':sum(len(v)>1 for v in byaddress.values()),'cohort_relation_empty_address_keys':sum(r['identifiant_dpe'] in ids and not r['cle_interop_adr'] for r in rels)}
(O/'derived/independent_join_check.json').write_text(json.dumps(checks,indent=2),encoding='utf-8')
units={'surface_habitable_logement':'m2; historical field, Sref equivalence not established','conso_5_usages_ep_m2':'kWh primary energy/m2/year','conso_5_usages_ef_m2':'kWh final energy/m2/year','emission_ges_5_usages_m2':'kg CO2eq/m2/year','identifiant_dpe':'certificate identifier, not dwelling','batiment_groupe_id':'BDNB building group, not dwelling','cle_interop_adr':'address key, not dwelling'}
schema={'encoding':'utf-8','delimiter':';','dpe_columns':list(rows[0]),'relation_columns':list(rels[0]),'selected_units':units,'dictionary_verification':'Original XLSX unavailable this run; units interpreted from preserved report/fields and legal definitions'}
(O/'derived/source_schema.json').write_text(json.dumps(schema,indent=2),encoding='utf-8')
print(json.dumps(stats));print(json.dumps(checks))
