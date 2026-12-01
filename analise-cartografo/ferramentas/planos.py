"""Agrega a medição quadro a quadro (<ROT>.npz) em planos e transições."""
import sys, json, numpy as np
ROT = sys.argv[1]
d = np.load(f'{ROT}.npz'); D = d['dados']; C = list(d['cols']); M = d['mascaras']
col = lambda k: D[:, C.index(k)]
dif, hd, z, dx, dy, rot, inl, area = (col(k) for k in ('dif', 'hist', 'z', 'dx', 'dy', 'rot', 'inl', 'area'))
luz, sat = col('luz'), col('sat'); N = len(D); FPS = 30
# ---- cortes secos: pico isolado de diferença com troca de cores (histograma)
med = np.array([np.median(dif[max(0, i - 15):i + 15]) for i in range(N)])
pico = (dif > np.maximum(8, 5 * med + 3)) & ((hd > .2) | ((dif > 20) & (hd > .08)) | (dif > 35))
pico[0] = False
cuts = []
for i in np.nonzero(pico)[0]:
    if not cuts or i - cuts[-1] > 3: cuts.append(int(i))
# ---- transições graduais: sequência de >=5 quadros com mudança moderada e contínua
grad = []; preto = []; i = 1
mod = (dif > 1.2) & (dif < 40)
while i < N:
    if mod[i] and not pico[i]:
        j = i
        while j + 1 < N and mod[j + 1] and not pico[j + 1]: j += 1
        if j - i >= 4:
            seg = slice(i, j + 1); hsum = float(hd[seg].sum()); lmin = float(luz[max(0, i - 2):j + 3].min())
            cam_ok = float(np.median(inl[seg]))
            if lmin < 22 and (luz[max(0, i - 3)] > 30 or luz[min(N - 1, j + 3)] > 30):
                preto.append([int(i), int(j + 1)])
            elif hsum > .35 and cam_ok < 500 and float(np.median(area[seg])) > .05:
                grad.append([int(i), int(j + 1)])
        i = j + 1
    else: i += 1
bordas = sorted(set([0] + cuts + [g[0] for g in grad] + [p_[0] for p_ in preto] + [N]))
P = []
for a, b in zip(bordas[:-1], bordas[1:]):
    if b - a < 3: continue
    s = slice(a + 1, b)  # quadros internos (movimento entre a+1.. b-1)
    zz = z[s]; zc = float(np.prod(zz)); n = b - a
    ddx, ddy = dx[s], dy[s]
    # tela 1080p: deslocamento acumulado do centro
    px, py = float(ddx.sum()), float(ddy.sum())
    vel = np.hypot(ddx, ddy); vz = np.abs(np.log(zz))
    def perfil(v):
        if len(v) < 15 or v.mean() < 1e-6: return None
        k = max(2, len(v) // 7); ini, fim, meio = v[:k].mean(), v[-k:].mean(), v[k:-k].mean()
        return [round(float(ini / (meio + 1e-9)), 2), round(float(fim / (meio + 1e-9)), 2)]
    # atraso: quadros até a câmera atingir 30 % da velocidade mediana
    mv = vz * 1000 + vel
    atraso = None
    if np.median(mv) > .05:
        q = np.nonzero(mv > .3 * np.median(mv))[0]; atraso = int(q[0]) if len(q) else None
    ar = area[s]
    # frequência dominante do movimento interno (ciclos)
    fr = None
    if len(ar) >= 64 and ar.mean() > .002:
        x = ar - ar.mean(); sp = np.abs(np.fft.rfft(x * np.hanning(len(x)))); f = np.fft.rfftfreq(len(x), 1 / FPS)
        sel = (f > .4) & (f < 8); fr = round(float(f[sel][np.argmax(sp[sel])]), 2) if sel.any() else None
    gr = D[s][:, [C.index(f'g{i}') for i in range(16)]].mean(0).reshape(4, 4)
    # paralaxe: com pan horizontal, diferença entre o fluxo residual do topo e de baixo
    pan_q = np.abs(ddx) > 1.0
    par = None
    if pan_q.sum() > 10:
        ft, fb = col('fx_t')[s][pan_q], col('fx_b')[s][pan_q]; dxp = ddx[pan_q]
        par = round(float(np.median((fb - ft) / (np.abs(dxp) + 1e-6) * np.sign(dxp))), 3)
    # perfil de velocidade da câmera em 10 partes (px/quadro na borda da tela 1080p: pan + zoom)
    vv = np.hypot(np.hypot(ddx, ddy), 960 * np.abs(np.log(np.clip(zz, 1e-3, None))))
    vv = np.where(inl[s] < 40, np.nan, vv)
    k10 = max(1, len(vv) // 10); perfil10 = [round(float(np.nanmean(vv[i * k10:(i + 1) * k10])) if np.isfinite(vv[i * k10:(i + 1) * k10]).any() else 0.0, 3) for i in range(10)] if len(vv) >= 10 else None
    tipo = None
    if perfil10:
        pf = np.array(perfil10); mx = pf.max()
        if mx < .3: tipo = 'parada'
        else:
            q = pf / mx
            # etapas: picos acima de 0,5 separados por vales abaixo de 0,25
            picos = 0; sub = False
            for x in q:
                if x >= .5 and not sub: picos += 1; sub = True
                elif x < .25: sub = False
            if picos >= 2: tipo = 'varias_etapas'
            elif q[0] < .35 and q[-1] < .35: tipo = 'sino'
            elif q[0] >= .6 and q[-1] < .35: tipo = 'freia'
            elif q[0] < .35 and q[-1] >= .6: tipo = 'acelera'
            elif q.min() > .45: tipo = 'constante'
            else: tipo = 'irregular'
    mask = np.unpackbits(M[a + 1:b], axis=1)[:, :48 * 27].reshape(-1, 27, 48).mean(0) if b - a > 2 else None
    P.append(dict(i=len(P), q0=int(a), q1=int(b), t0=round(a / FPS, 2), dur=round(n / FPS, 2),
                  zoom=round(zc, 4), zoom_pct_s=round((zc - 1) * 100 / (n / FPS), 3),
                  pan_x=round(px, 1), pan_y=round(py, 1), pan_px_s=round(float(np.hypot(px, py) / (n / FPS)), 2),
                  rot_total=round(float(rot[s].sum()), 3), rot_max=round(float(np.abs(rot[s]).max()), 3),
                  perfil_pan=perfil(vel), perfil_zoom=perfil(vz), atraso_q=atraso,
                  vel_px_q_mediana=round(float(np.median(vel)), 3), vel_px_q_p95=round(float(np.percentile(vel, 95)), 3),
                  tremor=round(float(np.std(np.diff(ddx)) + np.std(np.diff(ddy))), 3),
                  area_med=round(float(ar.mean()), 4), area_p90=round(float(np.percentile(ar, 90)), 4),
                  quadros_parados_pct=round(float((ar < .0005).mean() * 100), 1),
                  freq_mov_hz=fr, grade=[[round(float(v), 4) for v in r] for r in gr], paralaxe=par,
                  perfil10=perfil10, tipo_mov=tipo, fluxo_p95=round(float(np.median(col('fl_mag')[s])), 2),
                  luz=round(float(luz[s].mean()), 1), sat=round(float(sat[s].mean()), 1),
                  matiz=round(float(np.median(col('mat')[s])), 1), contraste=round(float(col('contraste')[s].mean()), 1),
                  bordas=round(float(col('borda')[s].mean()), 4),
                  mapa_mov=(np.round(mask, 3).tolist() if mask is not None else None)))
json.dump(dict(video=ROT, quadros=N, cortes=cuts, graduais=grad, preto=preto, planos=P), open(f'{ROT}_planos.json', 'w'))
dd = np.array([p['dur'] for p in P])
print(ROT, 'quadros', N, 'planos', len(P), 'cortes secos', len(cuts), 'graduais', len(grad), 'trechos no preto', len(preto),
      'dur mediana', np.median(dd), 'média', dd.mean().round(2))
