
"""Rebuild the ten archived PWL inputs from historical DNN waveform CSV, then compare."""
from pathlib import Path
import re, sys, math
from score_wta import table, interp
here=Path(__file__).resolve().parent
csvpath=Path(sys.argv[1]) if len(sys.argv)>1 else here.parent/'DNN_Level_Shifter'/'historical_waves_original.csv'
wave=table(csvpath)
arch=(here/'actual_500_proposed.sp').read_text(encoding='ascii')
rows=re.findall(r'^VINPUT(\d+)\s+(vl1outn\d+)\s+0\s+PWL\(\s*\n(.*?)^\+\s*\)',arch,re.M|re.S)
assert len(rows)==10
maxerr=0.; sizes=[]
with (here/'regenerated_pwl.sp').open('w',encoding='ascii',newline='\n') as target:
    for i,(ch,node,block) in enumerate(rows):
        assert int(ch)==i and node=='vl1outn%d'%(i+1)
        sources=wave[i]
        target.write(f'VINPUT{i} {node} 0 PWL(\n')
        points=[(float(time[:-1]),float(v)) for _,time,v in (l.split() for l in block.splitlines() if l.strip())]
        for t,original in points:
            if sources[0][0] <= t*1e-9 <= sources[-1][0]:
                v=interp(sources,t*1e-9)
            elif t*1e-9 < sources[0][0]:
                v=sources[0][1]
            else:
                v=sources[-1][1]
            maxerr=max(maxerr,abs(v-original))
            target.write(f'+ {t:.6f}n {v:.12e}\n')
        target.write('+ )\n'); sizes.append(len(points))
print(f'Points per channel: {sizes}; maximum absolute deviation from archived PWL = {maxerr:.12g} V')
if maxerr>1e-10:
    (here/'regenerated_pwl.sp').unlink()
    raise SystemExit('Retained the verified input; conversion parity failed, no substitute was delivered.')

