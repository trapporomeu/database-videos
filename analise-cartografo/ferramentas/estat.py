import json, sys, numpy as np
V = sys.argv[1:]
def pct(a, q): return float(np.percentile(a, q)) if len(a) else float('nan')
out = []
for v in V:
    J = json.load(open(f'{v}_planos.json')); P = J['planos']; N = J['quadros']
    dur = np.array([p['dur'] for p in P]); zps = np.array([p['zoom_pct_s'] for p in P]); pps = np.array([p['pan_px_s'] for p in P])
    longos = [p for p in P if p['dur'] >= 2]
    zl = np.array([p['zoom_pct_s'] for p in longos]); pl = np.array([p['pan_px_s'] for p in longos]); ztot = np.array([p['zoom'] for p in longos])
    parado = (np.abs(zl) < .25) & (pl < 3)
    aprox = zl >= .25; afast = zl <= -.25
    ptot = np.array([np.hypot(p['pan_x'], p['pan_y']) for p in longos])
    pz = [p['perfil_zoom'] for p in longos if p['perfil_zoom'] and abs(p['zoom_pct_s']) > .5]
    pp = [p['perfil_pan'] for p in longos if p['perfil_pan'] and p['pan_px_s'] > 8]
    at = [p['atraso_q'] for p in longos if p['atraso_q'] is not None]
    area = np.array([p['area_med'] for p in longos]); par = np.array([p['quadros_parados_pct'] for p in longos])
    fr = np.array([p['freq_mov_hz'] for p in longos if p['freq_mov_hz']])
    G = np.array([p['grade'] for p in longos]).mean(0)
    plx = np.array([p['paralaxe'] for p in longos if p['paralaxe'] is not None])
    luz = np.array([p['luz'] for p in P]); rot = np.array([p['rot_max'] for p in longos])
    pr = J['preto']; gr = J['graduais']
    r = dict(video=v, minutos=round(N / 30 / 60, 1), planos=len(P), cortes_secos=len(J['cortes']), mergulhos_no_preto=len(pr),
             fusoes=len(gr), dur_planos_s=dict(p10=pct(dur, 10), p25=pct(dur, 25), mediana=pct(dur, 50), p75=pct(dur, 75), p90=pct(dur, 90), media=float(dur.mean())),
             planos_por_min=round(len(P) / (N / 30 / 60), 1),
             cam_parada_pct=round(float(parado.mean() * 100), 1), aproxima_pct=round(float(aprox.mean() * 100), 1), afasta_pct=round(float(afast.mean() * 100), 1),
             zoom_pct_s=dict(p25=pct(np.abs(zl), 25), mediana=pct(np.abs(zl), 50), p75=pct(np.abs(zl), 75), p90=pct(np.abs(zl), 90)),
             zoom_total_aprox=dict(mediana=pct(ztot[aprox], 50), p90=pct(ztot[aprox], 90), max=float(ztot.max())),
             zoom_total_afast=dict(mediana=pct(ztot[afast], 50), min=float(ztot.min()) if len(ztot) else None),
             mergulho_mais30_pct=round(float(((ztot > 1.3) | (ztot < 1 / 1.3)).mean() * 100), 1),
             pan_px_s=dict(p25=pct(pl, 25), mediana=pct(pl, 50), p75=pct(pl, 75), p90=pct(pl, 90)),
             travelling_mais500px_pct=round(float((ptot > 500).mean() * 100), 1), pan_total_max=float(ptot.max()),
             perfil_zoom_ini_fim_sobre_meio=[pct([x[0] for x in pz], 50), pct([x[1] for x in pz], 50)], n_perfil_zoom=len(pz),
             perfil_pan_ini_fim_sobre_meio=[pct([x[0] for x in pp], 50), pct([x[1] for x in pp], 50)], n_perfil_pan=len(pp),
             desacelera_no_fim_pct=round(float(np.mean([x[1] < .6 for x in pz + pp]) * 100), 1) if pz + pp else None,
             acelera_no_inicio_pct=round(float(np.mean([x[0] < .6 for x in pz + pp]) * 100), 1) if pz + pp else None,
             atraso_inicio_s=dict(mediana=pct(at, 50) / 30, p90=pct(at, 90) / 30),
             rot_max_graus_p95=pct(rot, 95),
             area_mexe_por_quadro=dict(p25=pct(area, 25) * 100, mediana=pct(area, 50) * 100, p75=pct(area, 75) * 100, p90=pct(area, 90) * 100),
             quadros_parados_no_plano_pct_mediana=pct(par, 50),
             freq_mov_hz=dict(p25=pct(fr, 25), mediana=pct(fr, 50), p75=pct(fr, 75), n=len(fr)),
             onde_mexe_grade_4x4=[[round(float(x) * 100, 2) for x in row] for row in G],
             paralaxe=dict(n=len(plx), mediana=pct(plx, 50) if len(plx) else None, p90_abs=pct(np.abs(plx), 90) if len(plx) else None),
             luz=dict(p10=pct(luz, 10), mediana=pct(luz, 50), escuros_pct=round(float((luz < 60).mean() * 100), 1)),
             preto_durs=[round((b - a) / 30, 2) for a, b in pr][:30], fusoes_durs=[round((b - a) / 30, 2) for a, b in gr])
    from collections import Counter
    tc = Counter(p['tipo_mov'] for p in longos if p['tipo_mov'])
    r['tipo_movimento_camera_pct'] = {k: round(v * 100 / sum(tc.values()), 1) for k, v in tc.most_common()}
    out.append(r)
json.dump(out, open('estat_' + '_'.join(V) + '.json', 'w'), indent=1, ensure_ascii=False)
for r in out:
    print(json.dumps(r, ensure_ascii=False)[:3000]); print()
