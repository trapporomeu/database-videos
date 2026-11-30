"""Gera a narração de todos os blocos no Voicebox (app local, http://127.0.0.1:17493) e salva em narracao/b001.wav, b002.wav…
Depois rode `python montar.py blocos-<tema>.json` de novo: os tempos dos planos se ajustam ao áudio novo.

Roda NO SEU COMPUTADOR (o Voicebox só escuta em 127.0.0.1), com o Voicebox aberto. Só usa a biblioteca padrão do Python.

  python voz_voicebox.py --listar                       # mostra os perfis de voz
  python voz_voicebox.py --perfil "Curva de Nível"      # gera tudo (pula blocos que já têm arquivo)
  python voz_voicebox.py --perfil "Curva de Nível" --motor qwen --tamanho 1.7B --de 10 --ate 20 --refazer

Motores que falam português: qwen (Qwen3-TTS, voz clonada da sua amostra), qwen_custom_voice, chatterbox, kokoro (vozes integradas
Dora/Alex/Santa). Use sempre o MESMO perfil, motor e semente em todos os blocos para a voz não mudar no meio do vídeo.
"""
import argparse, json, os, sys, time, urllib.request, urllib.error

URL = 'http://127.0.0.1:17493'

def pedir(metodo, caminho, corpo=None, bruto=False, espera=600):
    req = urllib.request.Request(URL + caminho, method=metodo,
                                 data=json.dumps(corpo).encode() if corpo is not None else None,
                                 headers={'Content-Type': 'application/json', 'X-Voicebox-Client-Id': 'curva-de-nivel'})
    with urllib.request.urlopen(req, timeout=espera) as r:
        dados = r.read()
    return dados if bruto else json.loads(dados or b'null')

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
        corpo = dict(profile_id=p['id'], text=texto, language='pt', seed=a.semente, model_size=a.tamanho, normalize=True)
        if a.motor: corpo['engine'] = a.motor
        g = pedir('POST', '/generate', corpo)
        for _ in range(1800):                      # até 30 min por bloco (1ª vez baixa o modelo)
            try:
                audio = pedir('GET', f"/audio/{g['id']}", bruto=True); break
            except urllib.error.HTTPError as e:
                if e.code != 404: raise
                time.sleep(1)
        else:
            sys.exit(f'{nome}: o Voicebox não terminou a fala.')
        open(saida, 'wb').write(audio)
        print(f'{nome} ok ({len(texto.split())} palavras)')
    print('Pronto. Agora rode: python montar.py blocos-<tema>.json')

if __name__ == '__main__':
    main()
