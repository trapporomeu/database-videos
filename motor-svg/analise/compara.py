import json,numpy as np,sys
R=json.load(open('ref.json'));M=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'meu.json'))
ks=['L','Lstd','chroma','sat','a','b','bordas','vinheta','grao','cores','Ltopo','Lbase']
print(f"{'métrica':10s} {'ref_med':>8s} {'ref_p25':>8s} {'ref_p75':>8s} | {'meu_med':>8s} {'meu_p25':>8s} {'meu_p75':>8s}  diff%")
for k in ks:
    r=np.array([v[k] for v in R.values()]);m=np.array([v[k] for v in M.values()])
    rm,mm=np.median(r),np.median(m)
    print(f"{k:10s} {rm:8.3f} {np.percentile(r,25):8.3f} {np.percentile(r,75):8.3f} | {mm:8.3f} {np.percentile(m,25):8.3f} {np.percentile(m,75):8.3f}  {100*(mm-rm)/(abs(rm)+1e-6):+6.1f}")
for k in ['topo_rgb','base_rgb']:
    r=np.median([v[k] for v in R.values()],0);m=np.median([v[k] for v in M.values()],0)
    print(k,'ref #%02X%02X%02X'%tuple(int(x) for x in r),'meu #%02X%02X%02X'%tuple(int(x) for x in m))
