"""Gera a(s) thumbnail(s) do vídeo (1280x720 JPG) com as mesmas peças do motor.

Uso:
  python thumbnail.py thumb-<tema>.json            # todas as variantes -> thumbnail-<tema>-1.jpg, -2.jpg, -3.jpg
  python thumbnail.py thumb-<tema>.json --v 0      # só a primeira variante

Também grava thumbnail-<tema>-mosaico.jpg: as variantes lado a lado em tamanho grande e pequeno (como aparecem
no celular e na barra lateral do YouTube), para escolher a mais legível.
Especificação e regras: PROMPT-THUMBNAIL.md. Requer: pip install playwright && python -m playwright install chromium; ffmpeg.
"""
import argparse, glob, http.server, json, os, socketserver, subprocess, threading

AQUI = os.path.dirname(os.path.abspath(__file__))


def servidor():
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(s, *a, **k): super().__init__(*a, directory=AQUI, **k)
        def log_message(s, *a): pass
    srv = socketserver.ThreadingTCPServer(('127.0.0.1', 0), H); srv.daemon_threads = True
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, srv.server_address[1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('spec'); ap.add_argument('--v', type=int, default=None)
    a = ap.parse_args()
    caminho = os.path.join(AQUI, a.spec) if not os.path.isabs(a.spec) else a.spec
    spec = json.load(open(caminho, encoding='utf-8'))
    nome = os.path.splitext(os.path.basename(caminho))[0]
    tema = nome[6:] if nome.startswith('thumb-') else nome
    n = len(spec.get('variantes', [None]))
    quais = [a.v] if a.v is not None else list(range(n))
    pecas = ','.join(os.path.basename(p) for p in sorted(glob.glob(os.path.join(AQUI, 'pecas-*.js'))))
    srv, porta = servidor()
    from playwright.sync_api import sync_playwright
    saidas = []
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1280, 'height': 720})
        for v in quais:
            pg.goto(f'http://127.0.0.1:{porta}/thumbnail.html?s={nome}&v={v}&p={pecas}')
            pg.wait_for_function('window.PRONTO === true', timeout=60000)
            pg.wait_for_timeout(300)
            saida = os.path.join(AQUI, f'thumbnail-{tema}-{v + 1}.jpg')
            pg.locator('#thumb').screenshot(path=saida, type='jpeg', quality=93)
            saidas.append(saida); print('pronto:', os.path.basename(saida))
        b.close()
    srv.shutdown()
    if saidas:
        # mosaico: cada variante em 640x360 (grande) + 246x138 (tamanho de celular/lateral)
        ent = sum([['-i', s] for s in saidas], [])
        k = len(saidas)
        f = ''.join(f'[{i}:v]split[g{i}][p{i}];[g{i}]scale=640:360[G{i}];[p{i}]scale=246:138,pad=640:160:197:11:color=0x1b1b1b[P{i}];[G{i}][P{i}]vstack[c{i}];' for i in range(k))
        f += ''.join(f'[c{i}]' for i in range(k)) + (f'hstack=inputs={k}[out]' if k > 1 else 'null[out]')
        mos = os.path.join(AQUI, f'thumbnail-{tema}-mosaico.jpg')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *ent, '-filter_complex', f, '-map', '[out]', '-q:v', '3', mos], check=True)
        print('mosaico:', os.path.basename(mos))


if __name__ == '__main__':
    main()
