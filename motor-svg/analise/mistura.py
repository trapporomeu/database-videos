"""Confere a mistura de cenas de um vídeo contra a medida nos vídeos de referência.
Uso: python analise/mistura.py blocos-<tema>.json   (ou roteiro.json)"""
import json, sys, collections
# só 'exterior dia' (27 % do tempo) foi medido nos vídeos de referência; os demais são guia aproximado
ALVO = {'exterior dia': 27, 'noite/entardecer': 20, 'interior': 20, 'mapa/infográfico': 15, 'detalhe/documento': 18}
INT = {'interior', 'escritorio', 'hospital', 'tribunal', 'salaAula', 'cozinha'}
EXT = {'cidade', 'porto', 'baia', 'campo', 'floresta', 'mata', 'plantacao', 'vila', 'acampamento', 'cava', 'avenidaCentral', 'largoSaoFrancisco'}
def tipo(p):
    el = p.get('el', []); ts = {e.get('t') for e in el}
    def achar(lista):
        for e in lista:
            if e.get('t') == 'fundo': return e
            if e.get('t') == 'camada':
                r = achar(e.get('el', []))
                if r: return r
    f = achar(el) or {}
    nome = f.get('nome', ''); ceu = f.get('ceu', 'dia')
    tom = max([e.get('op', 0) for e in el if e.get('t') == 'tom' and e.get('cor', '').lower() in ('#101318', '#14203a', '#2a2422')] + [0])
    if ts & {'mapaReal', 'mapaRef', 'mapaBrasil', 'barras', 'grade', 'terra'} or nome == 'mapa': return 'mapa/infográfico'
    if nome == 'noite' or ceu in ('noite', 'poente') or tom >= .14: return 'noite/entardecer'
    if nome in INT: return 'interior'
    if nome in EXT or not f and ts & {'fachada'}: return 'exterior dia' if not ts & {'fachada'} else 'detalhe/documento'
    return 'detalhe/documento'
D = json.load(open(sys.argv[1] if len(sys.argv) > 1 else 'roteiro.json', encoding='utf-8'))
planos = [p for b in D['blocos'] for p in b['planos']] if 'blocos' in D else D['planos']
peso = (lambda p: p.get('dur', 0)) if 'blocos' not in D else (lambda p: 1)
c = collections.Counter()
for p in planos: c[tipo(p)] += peso(p)
n = sum(c.values()); print(f'{len(planos)} planos ({"por tempo" if "blocos" not in D else "por número de planos"})')
for k, alvo in ALVO.items():
    v = 100 * c[k] / n; print(f'  {k:18s} {v:5.1f} %   (alvo ~{alvo} %)  {"ok" if abs(v-alvo) <= 8 else "AJUSTAR"}')
ch = sum(1 for p in planos if p.get('chamada')); pg = sum(1 for p in planos if p.get('pergunta'))
print(f'chamadas: {ch}  ·  perguntas-gancho: {pg}')
