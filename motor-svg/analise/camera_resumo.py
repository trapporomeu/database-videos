import json, numpy as np, collections
FPS=6; K=1920/480
out={}; todos=[]
for v in ['sp','gp','fo','ce']:
    R=json.load(open(f'/home/claude/cam/{v}.json'))
    # cortes
    cut=[0]
    for r in R[1:]:
        if (r.get('hist') is not None and r['hist']<0.6) or (r['diff'] is not None and r['diff']>28) or (r['s'] is None and r['diff'] and r['diff']>10) or (r.get('inl') is not None and r['inl']<.25 and r['diff']>6):
            if r['i']-cut[-1]>=3: cut.append(r['i'])
    cut.append(len(R))
    for a,b in zip(cut[:-1],cut[1:]):
        seg=[r for r in R[a+1:b] if r['s'] is not None and r.get('inl',0)>.4]
        dur=(b-a)/FPS
        if dur<1.5 or len(seg)<(b-a-1)*.6: continue
        s=np.array([r['s'] for r in seg]);cx=np.array([r['cx'] for r in seg])*K;cy=np.array([r['cy'] for r in seg])*K;rot=np.array([r['rot'] for r in seg])
        lz=np.log(s).sum(); px=cx.sum(); py=cy.sum()
        # velocidade por segundo
        zs=np.log(s)*FPS; vx=cx*FPS; vy=cy*FPS
        def ease(x):
            n=len(x)
            if n<8 or abs(x.sum())<1e-6: return None
            q=max(2,n//5); ini=np.abs(x[:q]).mean(); mid=np.abs(x[q:-q]).mean(); fim=np.abs(x[-q:]).mean()
            return float((ini+fim)/2/(mid+1e-9))
        tipo=[]
        if abs(lz)<0.006 and abs(px)<12 and abs(py)<12: tipo=['parado']
        else:
            if lz>=0.006: tipo.append('aproxima')
            if lz<=-0.006: tipo.append('afasta')
            if abs(px)>=12: tipo.append('pan-dir' if px<0 else 'pan-esq')   # cena anda p/ esquerda = câmera vai p/ direita
            if abs(py)>=12: tipo.append('tilt-baixo' if py<0 else 'tilt-cima')
        hp=lambda x: float(np.std(x-np.convolve(x,np.ones(5)/5,'same'))) if len(x)>6 else 0
        todos.append(dict(v=v,t0=a/FPS,dur=dur,zoom_total=float(np.exp(lz)),zoom_pct_s=float(lz/dur*100),pan_x=float(-px),pan_y=float(-py),
            pan_px_s=float(np.hypot(px,py)/dur),rot_max=float(np.abs(rot).max()),ease_zoom=ease(zs) if abs(lz)>=0.006 else None,
            ease_pan=ease(vx) if abs(px)>=12 else None,tremor=hp(vx),tipo='+'.join(tipo)))
T=todos;n=len(T);print('planos analisados',n)
c=collections.Counter(t['tipo'] for t in T);print(c.most_common(12))
def pct(f):return round(100*sum(1 for t in T if f(t))/n,1)
z=[t for t in T if 'aproxima' in t['tipo'] or 'afasta' in t['tipo']]
print('parado %',pct(lambda t:t['tipo']=='parado'),'aproxima %',pct(lambda t:'aproxima' in t['tipo']),'afasta %',pct(lambda t:'afasta' in t['tipo']),'pan horizontal %',pct(lambda t:'pan' in t['tipo']),'tilt %',pct(lambda t:'tilt' in t['tipo']))
for nome,arr in [('zoom total do plano (aprox.)',[t['zoom_total'] for t in T if 'aproxima' in t['tipo']]),('zoom total (afasta)',[t['zoom_total'] for t in T if 'afasta' in t['tipo']]),
                 ('zoom %/s (aprox.)',[t['zoom_pct_s'] for t in T if 'aproxima' in t['tipo']]),('pan px/s (só pans)',[t['pan_px_s'] for t in T if 'pan' in t['tipo']]),
                 ('pan total px',[abs(t['pan_x']) for t in T if 'pan' in t['tipo']]),('duração planos',[t['dur'] for t in T]),
                 ('ease zoom (bordas/meio)',[t['ease_zoom'] for t in T if t['ease_zoom']]),('ease pan',[t['ease_pan'] for t in T if t['ease_pan']]),
                 ('rotação máx °',[t['rot_max'] for t in T]),('tremor px/quadro',[t['tremor'] for t in T])]:
    a=np.array(arr);print(f'{nome:28s} n={len(a):4d} p10={np.percentile(a,10):.3f} mediana={np.median(a):.3f} p90={np.percentile(a,90):.3f}')
json.dump(T,open('/home/claude/cam/planos.json','w'))
