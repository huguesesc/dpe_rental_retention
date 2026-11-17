import pathlib,urllib.request,json,hashlib,datetime,zlib,sys
O=pathlib.Path(__file__).resolve().parents[1]
def fetch(name,url,limit=2000000,start=None,size=None,expected=None):
 dest=O/'raw'/name
 if dest.exists():return dest
 headers={'User-Agent':'DPE-research-evidence-audit/1.0','Accept-Encoding':'identity'}
 if start is not None:headers['Range']=f'bytes={start}-{start+size-1}'
 rec={'name':name,'url':url,'retrieved_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'requested_range':headers.get('Range'),'expected_sha256':expected}
 try:
  with urllib.request.urlopen(urllib.request.Request(url,headers=headers),timeout=45) as resp:
   rec.update(status=resp.status,headers=dict(resp.headers),final_url=resp.url)
   if start is not None and (resp.status!=206 or not resp.headers.get('Content-Range','').startswith(f'bytes {start}-{start+size-1}/')):raise ValueError('Range not honored; body not downloaded')
   data=resp.read((size if size else limit)+1)
   if len(data)>(size if size else limit):raise ValueError('Response exceeds bounded limit')
  if size is not None and len(data)!=size:raise ValueError('Short range response')
  rec.update(bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
  if expected and rec['sha256']!=expected:dest=dest.with_name(dest.stem+'.different_vintage_'+rec['sha256'][:12]+dest.suffix)
  if dest.exists():assert dest.read_bytes()==data
  else:dest.write_bytes(data)
  rec['saved_as']=str(dest.relative_to(O))
  rec['hash_matches_previous']=None if expected is None else rec['sha256']==expected
 except Exception as e:rec['error']=repr(e)
 with (O/'logs/acquisition.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps(rec)+'\n')
 print(json.dumps(rec,ensure_ascii=True));return dest if dest.exists() else None
if __name__=='__main__':
 url='https://open-data.s3.fr-par.scw.cloud/bdnb_millesime_2023-01-a/millesime_2023-01-a_dep48/open_data_millesime_2023-01-a_dep48_csv.zip'
 for name,start,size,h in [('dpe_logement.deflate',33937789,373253,'9f4cfffb15b40ce3eed62552cb60793d53423d407fc955d45e6aa0500865267d'),('relations.deflate',138242,125980,'fb7ed04c07ec5e4211ab6366c4161a036fdac323ee5596765999c995d68d91a0')]:
  p=fetch(name,url,start=start,size=size,expected=h)
  if p:
   raw=zlib.decompress(p.read_bytes(),-15);target=p.with_suffix('.csv')
   if target.exists():assert target.read_bytes()==raw,'Refusing to replace retained decompressed source'
   else:target.write_bytes(raw)
   print(name,'decompressed',len(raw),hashlib.sha256(raw).hexdigest())
 fetch('bdnb_dictionary.xlsx','https://open-data.s3.fr-par.scw.cloud/bdnb_millesime_2023-01-a/millesime_2023-01-a_doc/documentation.xlsx',expected='ab59d3116481177a399660ad325c043af1782872974d54a52b97b11d742447c2')
