"""Depois de editar roteiro.json, rode isto para atualizar roteiro.js
(o roteiro.js é usado quando você abre o index.html com duplo clique)."""
import json, os
d = os.path.dirname(os.path.abspath(__file__))
for nome, var in (('roteiro', 'ROTEIRO'), ('roteiro-demo', 'ROTEIRO_DEMO')):
    p = os.path.join(d, nome + '.json')
    if not os.path.exists(p): continue
    rot = json.load(open(p, encoding='utf-8'))
    open(os.path.join(d, nome + '.js'), 'w', encoding='utf-8').write('window.' + var + '=' + json.dumps(rot, ensure_ascii=False) + ';\n')
    print(nome + '.js atualizado:', len(rot['planos']), 'planos,', round(sum(p.get('dur', 5) for p in rot['planos']), 1), 's')
