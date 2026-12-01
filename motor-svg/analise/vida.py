"""Mede a "vida" de cada plano e aponta planos parados e repetidos, comparando com a referência.

Uso (na pasta motor-svg):  python analise/vida.py [roteiro]      (padrão: roteiro)
Saída: tabela no terminal + analise/vida-<roteiro>.json

Como mede: para cada plano renderiza quadros a cada 0,5 s numa janela de até 4 s, com a CÂMERA CONGELADA e sem os textos
por cima, e soma a área da tela que mudou (= o que se mexe dentro da cena: gente, veículos, fumaça, gráficos), com o mesmo
desfoque, limiar e limpeza usados nos vídeos de referência.
Referência: nos MP4 dos 4 vídeos do canal de referência (janelas de 4 s, 480x270, câmera compensada) a área que se mexe
tem mediana 7 a 13 % e só 4 a 8 % das janelas ficam paradas. No MP4 do nosso v2, a mesma conta deu 2,2 % e 38 % —
de 3 a 6 vezes menos movimento. Este script mede o quadro limpo (sem compressão nem transições), que dá números menores:
o v2 aqui dá mediana 0,4 % e 69 % dos planos abaixo de 1,5 %. Por isso as metas abaixo estão na escala deste script:
  mediana >= 2 %; planos parados (< 0,3 %) <= 10 % do tempo; nenhum plano parado com mais de 5 s;
  cenário mais usado <= 20 % dos planos; poucos pares de planos quase iguais (> 30 s de distância).
Repetição medida nos MP4 (quadro a cada 2 s): referência 5–14 % dos quadros têm um quase-gêmeo a mais de 1 min;
o v2, 27 %. Cenas visualmente distintas: referência 18–22 por minuto; v2, 9,6.
"""
import http.server, json, os, socketserver, sys, threading
import numpy as np
from PIL import Image, ImageFilter
import io

AQUI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def servidor():
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(s, *a, **k): super().__init__(*a, directory=AQUI, **k)
        def log_message(s, *a): pass
    srv = socketserver.ThreadingTCPServer(('127.0.0.1', 0), H); srv.daemon_threads = True
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, srv.server_address[1]


def cinza(png):
    im = Image.open(io.BytesIO(png)).convert('L').resize((480, 270), Image.BILINEAR).filter(ImageFilter.GaussianBlur(.8))
    return np.asarray(im, dtype=np.int16)


def ahash(a):
    s = np.asarray(Image.fromarray(a.astype(np.uint8)).resize((16, 9), Image.BILINEAR), dtype=np.float32)
    return (s > s.mean()).flatten()


def main():
    nome = sys.argv[1] if len(sys.argv) > 1 else 'roteiro'
    srv, porta = servidor()
    from playwright.sync_api import sync_playwright
    res = []
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 960, 'height': 540})
        pg.goto(f'http://127.0.0.1:{porta}/index.html?render&r={nome}'); pg.wait_for_function('window.PRONTO === true', timeout=60000)
        pg.add_style_tag(content='#chamada,#pergunta,#plate,#papel,#card,#local,#dim,#fade,.ov{visibility:hidden!important}')
        planos = pg.evaluate('MOTOR.planos.map(p=>({t0:p.t0,dur:p.dur,fundo:((p.el||[]).find(e=>e.t==="fundo")||{}).nome||((p.el||[])[0]||{}).t||"-",tipos:(p.el||[]).map(e=>e.t)}))')
        for i, pl in enumerate(planos):
            t1 = pl['t0'] + pl['dur'] * .08
            janela = min(4.0, pl['dur'] * .85)
            tempos = [t1 + k * .5 for k in range(int(janela / .5) + 1)]
            qs = []
            for k, tt in enumerate(tempos):
                if k == 0:
                    pg.evaluate(f'MOTOR.renderAt({tt})'); cam = pg.evaluate('document.getElementById("cam").getAttribute("transform")')
                else:
                    pg.evaluate(f'MOTOR.renderAt({tt}); document.getElementById("cam").setAttribute("transform", {json.dumps(cam)})')
                qs.append(cinza(pg.screenshot(type='png')))
            mov = np.zeros(qs[0].shape, bool)
            for a, c in zip(qs, qs[1:]):
                d = np.abs(a - c) > 18
                im = Image.fromarray((d * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(3))
                mov |= np.asarray(im) > 0
            area = float(mov[6:-6, 6:-6].mean())
            res.append({'plano': i + 1, 't': round(pl['t0'], 1), 'dur': round(pl['dur'], 1), 'area': round(area * 100, 2), 'fundo': pl['fundo'],
                        'tipos': pl['tipos'], 'hash': ahash(qs[0]).tolist()})
            print(f"\r{i + 1}/{len(planos)}", end='', flush=True)
        b.close()
    srv.shutdown(); print()
    A = np.array([r['area'] for r in res]); D = np.array([r['dur'] for r in res])
    parados = [r for r in res if r['area'] < .3]
    print(f"planos: {len(res)}   área que se mexe: mediana {np.median(A):.1f} %  (meta >= 2 %)")
    print(f"planos parados (< 0,3 %): {len(parados)} = {100 * len(parados) / len(res):.0f} % dos planos, {100 * sum(r['dur'] for r in parados) / D.sum():.0f} % do tempo  (meta <= 10 % do tempo)")
    for r in parados:
        if r['dur'] > 5: print(f"  PARADO e longo: plano {r['plano']} em {int(r['t'] // 60)}:{r['t'] % 60:04.1f} ({r['dur']} s, {r['fundo']}, {', '.join(r['tipos'][:5])})")
    # repetição: quadros quase iguais longe um do outro
    H = np.array([r['hash'] for r in res])
    rep = []
    for i in range(len(res)):
        for j in range(i + 1, len(res)):
            if res[j]['t'] - res[i]['t'] > 30 and np.sum(H[i] != H[j]) <= 12:
                rep.append((res[i]['plano'], res[j]['plano']))
    print(f"pares de planos quase iguais (> 30 s de distância): {len(rep)}" + (f"  ex.: {rep[:8]}" if rep else ''))
    from collections import Counter
    cf = Counter(r['fundo'] for r in res)
    print('cenários mais usados:', ', '.join(f'{k} {v}×' for k, v in cf.most_common(6)), f'(o mais usado = {100 * cf.most_common(1)[0][1] / len(res):.0f} % dos planos; alvo <= 20 %)')
    for r in res: r.pop('hash')
    json.dump({'planos': res, 'repetidos': rep}, open(os.path.join(AQUI, 'analise', f'vida-{nome}.json'), 'w'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
