import pathlib,os,hashlib,json,shutil,datetime,csv,collections,zlib
O=pathlib.Path(__file__).resolve().parents[1];T=pathlib.Path(os.environ['TEMP']);receipt=[]
spec=[('research_discovery_20261025/bdnb48_dpe.deflate','dpe_logement.deflate','9f4cfffb15b40ce3eed62552cb60793d53423d407fc955d45e6aa0500865267d'),('research_discovery_20261025/bdnb48_dpe.csv','dpe_logement.csv','d1a0312c1474623f6423f67d0de150cac1019974bf346dc8fa2979c20c97d8b2'),('research_discovery_20261026/rel_batiment_groupe_dpe_logement.csv','relations.csv','ed91669368fca27ad9a7b60114418fc19d5f42af1f82760b1931d3cd48041817'),('research_discovery_20261025/ademe48_current.json','ademe_20261025.json','cdf82b50b360f1d18aa74fabce8fd01380945f44291e649c802fe149ed6cdb4b'),('research_discovery_20261026/three_linkage_records.json','ademe_linkage_20261026.json','f957004c28d13a558bc85c8cecd7a72266b3794a8d7e4a1cf27ab949b33947e5')]
for src,name,expected in spec:
 p=T/src;b=p.read_bytes();h=hashlib.sha256(b).hexdigest();dest=O/'raw'/name
 if not dest.exists():dest.write_bytes(b)
 else:assert dest.read_bytes()==b
 receipt.append(dict(source_path=str(p),destination='raw/'+name,bytes=len(b),sha256=h,expected=expected,match=h==expected,recovered_at=datetime.datetime.now().astimezone().isoformat(),status='Recovered existing project scratch; NOT fresh HTTP retrieval'))
for src,name in [('research_discovery_20261025/zip48_directory.json','original_zip_directory.json'),('research_discovery_20261025/ademe48_request.json','original_ademe_request.json'),('research_discovery_20261026/retrievals.json','original_retrievals_20261026.json'),('research_discovery_20261026/archive_directory.json','original_archive_directory.json'),('research_discovery_20261110/retrievals.json','original_retrievals_20261110.json')]:
 p=T/src;dest=O/'raw'/name
 if not dest.exists():shutil.copyfile(p,dest)
 receipt.append({'source_path':str(p),'destination':'raw/'+name,'sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'status':'Recovered original metadata; not independently authenticated response headers'})
(O/'logs/cache_recovery.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
assert zlib.decompress((O/'raw/dpe_logement.deflate').read_bytes(),-15)==(O/'raw/dpe_logement.csv').read_bytes()
rows=list(csv.DictReader((O/'raw/dpe_logement.csv').open(encoding='utf-8-sig'),delimiter=';'));rels=list(csv.DictReader((O/'raw/relations.csv').open(encoding='utf-8-sig'),delimiter=';'))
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
print(json.dumps(stats,indent=2));print('FIELDS',list(rows[0]));print('FIRST3',[{k:r[k] for k in r if any(s in k for s in ['altitude','surface','zone','type','date','identifiant','classe','conso','emission'])} for r in small if r['identifiant_dpe'] in ['2148E0110193B','2148E0172007N','2148E0258409R']])
