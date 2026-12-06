from pathlib import Path
import csv
from bisect import bisect_left
here = Path(__file__).resolve().parent
with (here/'SWCP_PPL_ParaRC_500data_07042025.csv').open(encoding='utf-8-sig',newline='') as f:
    raw=csv.reader(f)
    headers=next(raw)
    rows=list(raw)
channels=[]
for k in range(1,11):
    a,b=[j for j,s in enumerate(headers) if s.lower().startswith(f'v(vl1outn{k})')]
    seq=[]
    for row in rows:
        try: seq.append((float(row[a])*1e9,float(row[b])))
        except (ValueError,IndexError): continue
    assert all(x[0]<y[0] for x,y in zip(seq,seq[1:]))
    channels.append(([t for t,v in seq],[v for t,v in seq]))
def nearest(times,values,t):
    j=bisect_left(times,t)
    i=min((max(0,j-1),min(len(times)-1,j)),key=lambda n:abs(times[n]-t))
    return values[i]
out=[]
for i,t in enumerate(range(79,10060,20)):
    values=[nearest(x,y,t) for x,y in channels]
    pred=max(range(10),key=values.__getitem__)
    out.append((i,t,i%10,pred,int(pred==i%10)))
correct=sum(row[-1] for row in out)
with (here/'decision_samples.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.writer(f); w.writerow(['sample_index','time_ns','true_label','predicted_label','correct']); w.writerows(out)
print(f'{correct}/{len(out)} ({100*correct/len(out):.2f}%)')
assert len(out)==500
