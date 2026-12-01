"""Gera a narração de todos os blocos no Voicebox (app local, http://127.0.0.1:17493) e salva em narracao/b001.wav, b002.wav…
Depois rode `python montar.py blocos-<tema>.json` de novo: os tempos dos planos se ajustam ao áudio novo.

Roda NO SEU COMPUTADOR (o Voicebox só escuta em 127.0.0.1), com o Voicebox aberto. Só usa a biblioteca padrão do Python.

  python voz_voicebox.py --listar                       # mostra os perfis de voz
  python voz_voicebox.py --perfil "Curva de Nível"      # gera tudo (pula blocos que já têm arquivo)
  python voz_voicebox.py --perfil "Curva de Nível" --motor qwen --tamanho 1.7B --de 10 --ate 20 --refazer
  python voz_voicebox.py --takes 3                      # 3 versões de cada bloco (sementes diferentes) e fica com a MAIS EXPRESSIVA
  python voz_voicebox.py --instrucao "narrador de documentário, contando uma história com emoção"   # se o motor aceitar

ENTONAÇÃO: voz clonada no Qwen3-TTS copia o jeito de falar da AMOSTRA de referência. Amostra lida sem emoção = narração sem
emoção. O que mais resolve é regravar a amostra contando uma história (ver PROMPT-NARRACAO, "Entonação"). --takes ajuda gerando
versões diferentes e escolhendo a de maior variação de tom (precisa de numpy; sem numpy, fica com a primeira). As outras versões
ficam em narracao/takes/ para você trocar de ouvido.

Motores que falam português: qwen (Qwen3-TTS, voz clonada da sua amostra), qwen_custom_voice, chatterbox, kokoro (vozes integradas
Dora/Alex/Santa). Use sempre o MESMO perfil, motor e semente em todos os blocos para a voz não mudar no meio do vídeo.
"""
import argparse, json, os, sys, time, urllib.request, urllib.error, io, wave

URL = 'http://127.0.0.1:17493'

def pedir(metodo, caminho, corpo=None, bruto=False, espera=600):
    req = urllib.request.Request(URL + caminho, method=metodo,
                                 data=json.dumps(corpo).encode() if corpo is not None else None,
                                 headers={'Content-Type': 'application/json', 'X-Voicebox-Client-Id': 'curva-de-nivel'})
    with urllib.request.urlopen(req, timeout=espera) as r:
        dados = r.read()
    return dados if bruto else json.loads(dados or b'null')

def expressividade(dados):
    """Nota de entonação de um WAV: variação do tom (semitons) dentro de janelas de 3 s + um pouco da variação de volume.
    Usa numpy; sem numpy devolve 0 (todas as versões empatam e fica a primeira)."""
    try:
        import numpy as np
    except ImportError:
        return 0.0
    with wave.open(io.BytesIO(dados)) as w:
        sr, ch, n = w.getframerate(), w.getnchannels(), w.getnframes()
        a = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768
    if ch > 1: a = a.reshape(-1, ch).mean(1)
    J = int(sr * .04); P = int(sr * .01); f0 = []; en = []
    lo, hi = int(sr / 300), int(sr / 60)
    for i in range(0, len(a) - J, P):
        q = a[i:i + J] - a[i:i + J].mean(); e = float((q * q).mean()); en.append(e)
        if e < 1e-5: f0.append(0); continue
        c = np.correlate(q, q, 'full')[J - 1:]
        k = lo + int(np.argmax(c[lo:hi])) if hi < len(c) else 0
        f0.append(sr / k if k and c[k] > .45 * c[0] else 0)
    f0 = np.array(f0); en = np.array(en); w3 = 300; vs = []
    for i in range(0, len(f0) - w3 + 1, w3 // 2):
        m = f0[i:i + w3]; m = m[m > 0]
        if len(m) > 40: vs.append(np.std(12 * np.log2(m / np.median(m))))
    tom = float(np.median(vs)) if vs else 0.0
    v = 10 * np.log10(en[en > 1e-5] + 1e-12)
    vol = float(np.percentile(v, 90) - np.percentile(v, 10)) if len(v) > 20 else 0.0
    return min(tom, 6.0) + 0.05 * min(vol, 30.0)   # tom acima de 6 semitons = provável erro de medição

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--listar', action='store_true')
    ap.add_argument('--perfil', default='Adam Narrador', help='nome (ou id) do perfil de voz no Voicebox (padrão do canal: Adam Narrador)')
    ap.add_argument('--motor', default='qwen', help='qwen | qwen_custom_voice | chatterbox | kokoro … (padrão: o do perfil)')
    ap.add_argument('--tamanho', default='1.7B', help='1.7B ou 0.6B (Qwen)')
    ap.add_argument('--semente', type=int, default=1904)
    ap.add_argument('--texto', default='narracao.txt')
    ap.add_argument('--de', type=int, default=1); ap.add_argument('--ate', type=int, default=99999)
    ap.add_argument('--refazer', action='store_true')
    ap.add_argument('--takes', type=int, default=1, help='versões por bloco (sementes semente, semente+1…); fica a mais expressiva')
    ap.add_argument('--instrucao', default='', help='instrução de entrega (só funciona se o motor aceitar; o Voicebox avisa se recusar)')
    a = ap.parse_args()
    try:
        pedir('GET', '/health', espera=5)
    except Exception:
        sys.exit('O Voicebox não respondeu em 127.0.0.1:17493. Abra o app e espere ficar "Online" em Configurações › Geral.')
    perfis = pedir('GET', '/profiles')
    if a.listar:
        for p in perfis: print(f"{p['name']:35s} id={p['id']}  idioma={p['language']}  tipo={p.get('voice_type')}  motor={p.get('preset_engine') or '-'}")
        return
    p = next((p for p in perfis if a.perfil in (p['name'], p['id'])), None)
    if not p: sys.exit(f'Perfil "{a.perfil}" não encontrado. Use --listar.')
    os.makedirs('narracao', exist_ok=True)
    linhas = [l.split(': ', 1) for l in open(a.texto, encoding='utf-8').read().splitlines() if ': ' in l]
    for nome, texto in linhas:
        n = int(nome[1:])
        if not (a.de <= n <= a.ate): continue
        saida = os.path.join('narracao', nome + '.wav')
        if os.path.exists(saida) and not a.refazer: continue
        versoes = []
        for k in range(max(1, a.takes)):
            corpo = dict(profile_id=p['id'], text=texto, language='pt', seed=a.semente + k, model_size=a.tamanho, normalize=True)
            if a.motor: corpo['engine'] = a.motor
            if a.instrucao: corpo['instruct'] = a.instrucao
            try:
                g = pedir('POST', '/generate', corpo)
            except urllib.error.HTTPError as e:
                if a.instrucao and e.code in (400, 422):
                    sys.exit(f'O Voicebox recusou a instrução ({e.code}): {e.read()[:300]!r}. Rode sem --instrucao.')
                raise
            for _ in range(1800):                      # até 30 min por bloco (1ª vez baixa o modelo)
                try:
                    audio = pedir('GET', f"/audio/{g['id']}", bruto=True); break
                except urllib.error.HTTPError as e:
                    if e.code != 404: raise
                    time.sleep(1)
            else:
                sys.exit(f'{nome}: o Voicebox não terminou a fala.')
            versoes.append((expressividade(audio) if a.takes > 1 else 0.0, k, audio))
        if a.takes > 1:
            os.makedirs(os.path.join('narracao', 'takes'), exist_ok=True)
            for nota, k, au in versoes:
                open(os.path.join('narracao', 'takes', f'{nome}_s{a.semente + k}.wav'), 'wb').write(au)
            nota, k, audio = max(versoes, key=lambda v: v[0])
            print(f'{nome}: versões ' + ', '.join(f's{a.semente + kk}={nn:.2f}' for nn, kk, _ in versoes) + f' -> fica s{a.semente + k}')
        open(saida, 'wb').write(audio)
        print(f'{nome} ok ({len(texto.split())} palavras)')
    print('Pronto. Agora rode: python montar.py blocos-<tema>.json')

if __name__ == '__main__':
    main()
