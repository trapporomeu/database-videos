import json,numpy as np,sys
def tipo(v):
    t=v['topo_rgb'];azul=t[2]>t[0]+4
    if v['L']<35: return 'noite/escuro'
    if azul and v['Ltopo']>62: return 'exterior_dia'
    return 'outros'
R=json.load(open('ref.json'));M=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'meu.json'))
ks=['L','Lstd','chroma','sat','b','bordas','vinheta','Ltopo','Lbase']
for T in ['exterior_dia','outros','noite/escuro']:
    r=[v for v in R.values() if tipo(v)==T];m=[v for v in M.values() if tipo(v)==T]
    print(f'== {T}: ref {len(r)} ({100*len(r)/len(R):.0f}%)  meu {len(m)} ({100*len(m)/len(M):.0f}%)')
    if not r or not m: continue
    for k in ks:
        a=np.median([x[k] for x in r]);b=np.median([x[k] for x in m]);print(f'   {k:8s} ref {a:7.3f}  meu {b:7.3f}  {100*(b-a)/(abs(a)+1e-6):+6.1f}%')
    for k in ['topo_rgb','base_rgb']:
        a=np.median([x[k] for x in r],0);b=np.median([x[k] for x in m],0)
        print('  ',k,'ref #%02X%02X%02X'%tuple(int(x) for x in a),'meu #%02X%02X%02X'%tuple(int(x) for x in b))
