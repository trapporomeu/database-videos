"""Depois de editar roteiro.json, rode isto para atualizar roteiro.js
(o roteiro.js é usado quando você abre o index.html com duplo clique)."""
import json, os
d = os.path.dirname(os.path.abspath(__file__))
rot = json.load(open(os.path.join(d, 'roteiro.json'), encoding='utf-8'))
open(os.path.join(d, 'roteiro.js'), 'w', encoding='utf-8').write('window.ROTEIRO=' + json.dumps(rot, ensure_ascii=False) + ';\n')
print('roteiro.js atualizado:', len(rot['planos']), 'planos,', round(sum(p.get('dur', 5) for p in rot['planos']), 1), 's')
