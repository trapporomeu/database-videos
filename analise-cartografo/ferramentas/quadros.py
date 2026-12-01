"""Mede TODOS os quadros de um vídeo (30 fps, analisado em 480x270).
Saída: <rot>.npz com, por quadro: diferença para o anterior (corte), transformação global (zoom, dx, dy, rotação, inliers),
movimento residual (área, grade 4x4, intensidade), fluxo óptico residual por faixa (topo/meio/baixo, dx/dy), cor (luz, saturação,
matiz), e a máscara de movimento compactada (48x27 bits)."""
import sys, subprocess, numpy as np, cv2, time
cv2.setNumThreads(1)
V, ROT = sys.argv[1], sys.argv[2]
W, H = 480, 270
cmd = ['ffmpeg', '-nostdin', '-v', 'error', '-i', V, '-vf', f'scale={W}:{H}:flags=area', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-']
if len(sys.argv) > 3: cmd[4:4] = ['-t', sys.argv[3]]
p = subprocess.Popen(cmd, stdout=subprocess.PIPE, bufsize=W * H * 3 * 8)
orb = cv2.ORB_create(1200, fastThreshold=12)
bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
cols = ['dif', 'hist', 'z', 'dx', 'dy', 'rot', 'inl', 'area', 'mag'] + [f'g{i}' for i in range(16)] + \
       ['fx_t', 'fy_t', 'fx_m', 'fy_m', 'fx_b', 'fy_b', 'fl_mag', 'luz', 'sat', 'mat', 'contraste', 'borda']
R = []; M = []
prev = None; kp0 = des0 = None; hist0 = None; pg_small = None
t0 = time.time(); n = 0
while True:
    buf = p.stdout.read(W * H * 3)
    if len(buf) < W * H * 3: break
    f = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
    g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY); gb = cv2.GaussianBlur(g, (3, 3), 0)
    hsv = cv2.cvtColor(cv2.resize(f, (160, 90), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2HSV)
    hist = cv2.calcHist([hsv], [0, 1], None, [16, 8], [0, 180, 0, 256]); cv2.normalize(hist, hist, 1, 0, cv2.NORM_L1)
    kp, des = orb.detectAndCompute(gb, None)
    row = [0.0] * len(cols); mask = np.zeros((27, 48), bool)
    luz = float(g.mean()); sat = float(hsv[..., 1].mean()); mat = float(np.median(hsv[..., 0][hsv[..., 1] > 40])) if (hsv[..., 1] > 40).any() else -1
    cont = float(g.std()); borda = float(cv2.Canny(g, 60, 140).mean() / 255)
    if prev is not None:
        dif = float(cv2.absdiff(gb, prev).mean()); hd = float(cv2.compareHist(hist, hist0, cv2.HISTCMP_BHATTACHARYYA))
        Mt = None; inl = 0
        if des is not None and des0 is not None and len(kp) > 15 and len(kp0) > 15:
            m = bf.match(des0, des)
            if len(m) > 15:
                a = np.float32([kp0[x.queryIdx].pt for x in m]); b = np.float32([kp[x.trainIdx].pt for x in m])
                Mt, inm = cv2.estimateAffinePartial2D(a, b, ransacReprojThreshold=1.5, maxIters=2000, confidence=.995)
                inl = int(inm.sum()) if inm is not None else 0
        if Mt is None: Mt = np.float32([[1, 0, 0], [0, 1, 0]])
        s = float(np.sqrt(abs(np.linalg.det(Mt[:, :2])))); rot = float(np.degrees(np.arctan2(Mt[1, 0], Mt[0, 0])))
        # deslocamento do CENTRO da tela (independe da origem), em px de 1080p
        c = np.array([W / 2, H / 2, 1]); cc = Mt @ c; dx, dy = (cc[0] - W / 2) * 4, (cc[1] - H / 2) * 4
        w = cv2.warpAffine(prev, Mt, (W, H), borderMode=cv2.BORDER_REPLICATE)
        d = cv2.absdiff(w, gb); d[:6] = 0; d[-6:] = 0; d[:, :6] = 0; d[:, -6:] = 0
        mv = cv2.morphologyEx((d > 18).astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
        area = float(mv.mean()); mag = float(d[mv > 0].mean()) if mv.any() else 0.0
        gr = mv.reshape(4, H // 4, 4, W // 4).mean((1, 3)).flatten().tolist() if H % 4 == 0 else cv2.resize(mv.astype(np.float32), (4, 4), interpolation=cv2.INTER_AREA).flatten().tolist()
        mask = cv2.resize(mv.astype(np.float32), (48, 27), interpolation=cv2.INTER_AREA) > .08
        # fluxo óptico denso (160x90) depois de compensar a câmera -> paralaxe e direção do movimento interno
        sm = cv2.resize(gb, (160, 90), interpolation=cv2.INTER_AREA); wsm = cv2.resize(w, (160, 90), interpolation=cv2.INTER_AREA)
        fl = cv2.calcOpticalFlowFarneback(wsm, sm, None, .5, 2, 9, 2, 5, 1.1, 0)
        band = lambda y0, y1: (float(np.median(fl[y0:y1, :, 0])) * 12, float(np.median(fl[y0:y1, :, 1])) * 12)
        ft, fm, fb = band(0, 30), band(30, 60), band(60, 90)
        flm = float(np.percentile(np.hypot(fl[..., 0], fl[..., 1]), 95)) * 12
        row = [dif, hd, s, dx, dy, rot, inl, area, mag] + gr + [ft[0], ft[1], fm[0], fm[1], fb[0], fb[1], flm, luz, sat, mat, cont, borda]
    else:
        row[2] = 1.0; row[-5:] = [luz, sat, mat, cont, borda]
    R.append(row); M.append(np.packbits(mask.flatten()))
    prev, kp0, des0, hist0 = gb, kp, des, hist; n += 1
    if n % 3000 == 0: print(ROT, n, f'{n / (time.time() - t0):.1f} q/s', flush=True)
np.savez_compressed(f'{ROT}.npz', dados=np.array(R, np.float32), cols=np.array(cols), mascaras=np.array(M, np.uint8))
print(ROT, 'FIM', n, 'quadros', f'{time.time() - t0:.0f}s', flush=True)
