from pathlib import Path
import csv
HERE=Path(__file__).resolve().parent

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


def replay():
    from mt0_reader import read_mt0
    rr=read_mt0(HERE/'proposed_490.mt0')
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



if __name__ == '__main__':
    replay()
