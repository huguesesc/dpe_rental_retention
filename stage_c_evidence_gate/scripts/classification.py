"""2024 threshold-only classifier. No 3CL recomputation or official attestation."""
from pathlib import Path
from decimal import Decimal,ROUND_FLOOR
import csv
O=Path(__file__).resolve().parents[1]
TABLE={Decimal(r['sref_m2']):{k:Decimal(v) for k,v in r.items()} for r in csv.DictReader((O/'derived/legal_thresholds_2024.csv').open(encoding='utf-8'))}
def thresholds(area,high=False):
 a=Decimal(str(area))
 if not a.is_finite() or a<=0:raise ValueError('positive finite reference area required')
 a=min(Decimal(40),max(Decimal(8),a));lo=a.to_integral_value(rounding=ROUND_FLOOR);hi=min(lo+1,Decimal(40));weight=a-lo
 d={k:TABLE[lo][k]+weight*(TABLE[hi][k]-TABLE[lo][k]) for k in TABLE[lo]}
 if high:
  for c in 'ef':
   for p in ['ep','ges']:d[p+'_'+c]=d['high_'+p+'_'+c]
 return d

def classify(area,ep,ges,high=False):
 d=thresholds(area,high);values=[Decimal(str(x)) for x in [ep,ges]]
 if any(not x.is_finite() or x<0 for x in values):raise ValueError('nonnegative finite indicators required')
 e,g=[x.to_integral_value(rounding=ROUND_FLOOR) for x in values]
 ei=next((i for i,c in enumerate('abcdef') if e<d['ep_'+c]),6);gi=next((i for i,c in enumerate('abcdef') if g<d['ges_'+c]),6)
 return {'label':'ABCDEFG'[max(ei,gi)],'energy_label':'ABCDEFG'[ei],'ges_label':'ABCDEFG'[gi],'ep_floor':str(e),'ges_floor':str(g)}

def treatment(old,new):
 if new is None:return 'UNRESOLVED'
 if old=='G' and new=='F':return 'G_to_F_deadline_relief_FG_freeze_remains'
 if old=='F' and new=='E':return 'F_to_E_leaves_FG_and_defers_deadline'
 return old+'_to_'+new
