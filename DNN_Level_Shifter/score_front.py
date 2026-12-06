
"""TCAS-I archived sequential experiment; no external dependencies."""
import csv, re, math, sys, bisect
from pathlib import Path
HERE=Path(__file__).resolve().parent

def table(path):
    with path.open(encoding='utf-8-sig',newline='') as f:
        rd=csv.reader(f); header=next(rd)
        pairs=[]
        for ch in range(1,11):
            indexes=[i for i,h in enumerate(header) if h.lower().startswith('v(vl1outn%d)'%ch)]
            assert len(indexes)==2 and header[indexes[0]].endswith(' X') and header[indexes[1]].endswith(' Y'), ch
            pairs.append(indexes)
        rows=[r for r in rd if any(r)]
    series=[[(float(r[x]),float(r[y])) for r in rows if r[x] and r[y]] for x,y in pairs]
    for seq in series:
        assert len(seq)==len(rows) and all(math.isfinite(t) and math.isfinite(y) for t,y in seq)
        assert all(seq[i][0]<seq[i+1][0] for i in range(len(seq)-1))
    return series

def write_csv(path,header,rows):
    with path.open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f);w.writerow(header);w.writerows(rows)

def labels():
    with (HERE/'labels_500.csv').open(encoding='utf-8-sig',newline='') as f:
        rows=list(csv.DictReader(f))
    assert len(rows)==500 and [int(x['sample_index']) for x in rows]==list(range(500))
    digits=[int(x['label']) for x in rows]
    assert all(digits.count(d)==50 for d in range(10))
    return digits

def interp(seq,t):
    i=bisect.bisect_left(seq,(t,-math.inf))
    if i<len(seq) and math.isclose(seq[i][0],t,rel_tol=0,abs_tol=1e-17): return seq[i][1]
    if i>0 and math.isclose(seq[i-1][0],t,rel_tol=0,abs_tol=1e-17): return seq[i-1][1]
    assert 0<i<len(seq),(t,i)
    a,y=seq[i-1];b,z=seq[i]
    return y+(z-y)*((t-a)/(b-a))

def front():
    waves=table(HERE/'historical_waves_original.csv')
    common=all([t for t,_ in s]==[t for t,_ in waves[0]] for s in waves)
    sigs=['v_vl1outn%d_V'%i for i in range(1,11)]
    if common:
        write_csv(HERE/'dnn_output_waveforms.csv',['time_s']+sigs,
            ([r[0][0]]+[p[1] for p in r] for r in zip(*waves)))
    else:
        columns=[]
        for i,seq in enumerate(waves):
            write_csv(HERE/('dnn_output_ch%d.csv'%(i+1)),['time_s',sigs[i]],seq)
    ev=[]
    for i,truth in enumerate(labels()):
        t=78+20*i
        v=[interp(s,t*1e-9) for s in waves]
        pred=max(range(10),key=v.__getitem__)
        ev.append([t,i,truth,pred,int(pred==truth)]+v)
    n=sum(r[4] for r in ev)
    write_csv(HERE/'front_decision_samples.csv',['time_ns','sample_index','true_label','argmax_digit','correct']+sigs,ev)
    print(f'Front argmax at 78 + 20*k ns: {n}/{len(ev)} ({100*n/len(ev):.0f}%, rounded); shared time axis={common}; source rows={len(waves[0])}')
    assert n==489

def replay():
    from finesim_data import read_mt0
    rr=read_mt0(HERE/'proposed_06.mt0')
    assert rr['row_count']==1
    m=rr['rows'][0]; ev=[]
    for i,truth in enumerate(labels()):
        v=[m['y1_%d_%03d'%(j,i)] for j in range(10)]
        pred=max(range(10),key=v.__getitem__)
        keep=v[truth]>=0.9 and all(x<0.1 for j,x in enumerate(v) if j!=truth)
        ev.append([85+20*i,i,truth,pred,int(keep)]+v)
    n=sum(x[4] for x in ev)
    write_csv(HERE/'wta_decision_samples.csv',['time_ns','sample_index','true_label','argmax_digit','strict_correct']+['out%d_V'%j for j in range(10)],ev)
    print(f'WTA strict decision at 85 + 20*k ns: {n}/{len(ev)} ({100*n/len(ev):.1f}%); saved decision samples, not continuous waveforms')
    assert n==483

if __name__=='__main__':
    {'front':front, 'replay':replay}[sys.argv[1]]()

