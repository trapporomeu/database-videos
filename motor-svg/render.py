"""Grava o roteiro como MP4 (1920x1080) quadro a quadro.

Requisitos (uma vez):  pip install playwright   &&   python -m playwright install chromium
                       ffmpeg instalado e no PATH  (https://ffmpeg.org)
Uso:
  python render.py                          # vídeo inteiro -> video.mp4
  python render.py --de 0 --ate 20          # só um trecho (em segundos), para testar
  python render.py --workers 4              # 4 navegadores em paralelo (mais rápido)
  python render.py --audio narracao.mp3     # junta a narração/trilha no final
  python render.py --fps 30 --jpg           # jpg = bem mais rápido, qualidade quase igual
"""
import argparse, http.server, json, math, os, socketserver, subprocess, sys, threading, time
from concurrent.futures import ProcessPoolExecutor
AQUI = os.path.dirname(os.path.abspath(__file__))

def servidor():
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(s, *a, **k): super().__init__(*a, directory=AQUI, **k)
        def log_message(s, *a): pass
    srv = socketserver.ThreadingTCPServer(('127.0.0.1', 0), H); srv.daemon_threads = True
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, srv.server_address[1]

def trecho(args):
    idx, f0, f1, fps, porta, jpg, saida, nome = args
    from playwright.sync_api import sync_playwright
    fmt = 'mjpeg' if jpg else 'png'
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-c:v', fmt, '-framerate', str(fps), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', saida], stdin=subprocess.PIPE)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1920, 'height': 1080})
        pg.goto(f'http://127.0.0.1:{porta}/index.html?render&r={nome}'); pg.wait_for_function('window.PRONTO === true', timeout=60000)
        for f in range(f0, f1):
            pg.evaluate(f'renderAt({f / fps})')
            img = pg.screenshot(type='jpeg' if jpg else 'png', **({'quality': 92} if jpg else {}))
            ff.stdin.write(img)
            if idx == 0 and (f - f0) % (fps * 5) == 0:
                print(f'  trecho 1: {f - f0}/{f1 - f0} quadros', flush=True)
        b.close()
    ff.stdin.close(); ff.wait()
    return saida

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--de', type=float, default=0); ap.add_argument('--ate', type=float, default=None)
    ap.add_argument('--fps', type=int, default=None); ap.add_argument('--workers', type=int, default=max(1, (os.cpu_count() or 2) // 2))
    ap.add_argument('--audio', default=None); ap.add_argument('--jpg', action='store_true'); ap.add_argument('--saida', default='video.mp4'); ap.add_argument('--roteiro', default='roteiro')
    a = ap.parse_args()
    rot = json.load(open(os.path.join(AQUI, a.roteiro + '.json'), encoding='utf-8'))
    fps = a.fps or rot.get('fps', 30); total = sum(p.get('dur', 5) for p in rot['planos'])
    ate = min(a.ate or total, total); f0, f1 = int(a.de * fps), int(ate * fps)
    n = max(1, min(a.workers, (f1 - f0) // fps or 1)); passo = math.ceil((f1 - f0) / n)
    srv, porta = servidor()
    os.makedirs(os.path.join(AQUI, '_trechos'), exist_ok=True)
    jobs = [(i, f0 + i * passo, min(f1, f0 + (i + 1) * passo), fps, porta, a.jpg, os.path.join(AQUI, '_trechos', f't{i:03d}.mp4'), a.roteiro) for i in range(n)]
    print(f'{f1 - f0} quadros ({(f1 - f0) / fps:.1f} s) em {n} processo(s)…'); t = time.time()
    with ProcessPoolExecutor(n) as ex: partes = list(ex.map(trecho, jobs))
    lista = os.path.join(AQUI, '_trechos', 'lista.txt')
    open(lista, 'w').write(''.join(f"file '{os.path.basename(x)}'\n" for x in partes))
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lista]
    if a.audio: cmd += ['-ss', str(a.de), '-i', a.audio, '-map', '0:v', '-map', '1:a', '-c:a', 'aac', '-b:a', '192k', '-shortest']
    cmd += ['-c:v', 'copy', a.saida]
    subprocess.run(cmd, check=True); srv.shutdown()
    print(f'pronto: {a.saida}  ({time.time() - t:.0f} s)')

if __name__ == '__main__':
    main()
