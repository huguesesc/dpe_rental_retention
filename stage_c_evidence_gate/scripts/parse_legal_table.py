import pathlib,re,json,csv
O=pathlib.Path(__file__).resolve().parents[1];text=json.loads((O/'raw/web_legal_rpls_capture.json').read_text(encoding='utf-8'))
def table(a,b,n):
 vals=[]
 for line in text.splitlines():
  m=re.match(r'L(\d+): (.*)',line)
  if m and a<=int(m[1])<=b:
   v=re.sub(r'[^0-9]','',m[2])
   if v:vals.append(int(v))
 assert len(vals)==33*n,(len(vals),n)
 return [vals[i:i+n] for i in range(0,len(vals),n)]
normal=table(321,749,13);high=table(762,926,5)
cols=['sref_m2']+[p+'_'+c for c in 'abcdef' for p in ['ep','ges']]
with (O/'derived/legal_thresholds_2024.csv').open('w',newline='',encoding='utf-8') as f:
 w=csv.writer(f);w.writerow(cols+['high_ep_e','high_ges_e','high_ep_f','high_ges_f'])
 for x,y in zip(normal,high):assert x[0]==y[0];w.writerow(x+y[1:])
print('parsed',len(normal),len(high))
