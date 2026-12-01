"""Demonstração das regras novas de cena (v9) no capítulo "O mata-mosquitos" da Revolta da Vacina v2.
Mesmo texto e mesma voz (narracao/b040.wav … b050.wav); só as cenas foram reescritas:
- toda cena tem uma AÇÃO visível (gente fazendo algo, líquido, inseto, porta, número que muda);
- a mesma situação é coberta em 2–4 planos de distâncias diferentes (geral → médio → close), como na referência;
- closes com expressão; multidões com vida; números explicados por objetos que se transformam (pictograma que some).
Saída: roteiro-demo-mosquitos.json/.js + demo-mosquitos.wav. Gravar:
  python render.py --roteiro roteiro-demo-mosquitos --audio demo-mosquitos.wav --saida demo-mosquitos.mp4   (ver render.py)"""
import json, os, subprocess, wave
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(AQUI, 'gerar_revolta_longa.py'), encoding='utf-8').read()
ns = {}; exec(src[:src.index('# ---------------------------------------------------------------- ABERTURA')], ns)
F, C, P, T, cam, pl = (ns[k] for k in ('F', 'C', 'P', 'T', 'cam', 'pl'))
OC, RA, SEPIA, NOITE, POENTE, MAPA, CH = (ns[k] for k in ('OC', 'RA', 'SEPIA', 'NOITE', 'POENTE', 'MAPA', 'CH'))
SAN = ['#E9E4D8', '#E9E4D8', 'kepi']
AG = dict(paleto='#E9E4D8', camisa='#E9E4D8', calca='#E9E4D8', chapeu='kepi', pele='#C68A62', bigode=True)       # agente sanitário
AG2 = dict(AG, pele='#8A5438', bigode=False)
JALECO = dict(paleto='#F4F1EA', camisa='#F4F1EA', calca='#3A3632')
MOR = dict(pele='#6E4029', camisa='#E4D9C2', calca='#4A4540', cabelo='#1D1714', suspensorio=True)               # morador
MORA = dict(pele='#8A5438', vestido='#7A5E54', cabelo='#1D1714', coque=True)                                      # moradora
def seg(dx=140, dy=0, z=1.12): return dict(z=[z, z * 1.02], c=[[960 - dx / 2, 560 - dy / 2], [960 + dx / 2, 560 + dy / 2]])
def push(z0=1.0, z1=1.08, c=(960, 540)): return cam(z0, z1, c)
GARRAFAS = '<g transform="translate(1180 930)">' + ''.join(f'<rect x="{x}" y="-{h}" width="22" height="{h}" rx="6" fill="{c}" opacity=".85"/><rect x="{x+7}" y="-{h+18}" width="8" height="20" fill="{c}"/>'
                                                     for x, h, c in ((0, 70, '#5E7E4F'), (34, 84, '#7A5A3C'), (70, 64, '#4F6E9A'))) + '</g>'

B = []
def bloco(i, planos, **cab): B.append(dict(fonte=i, planos=planos, **cab))

# 40 — Para cuidar da saúde, Rodrigues Alves chamou um médico jovem, que tinha estudado no Instituto Pasteur, em Paris.
bloco(40, [
  pl([F('interior', parede='#E3DCC8', lambri='#5E4A3A', piso='#6B5040'), T('janela', x=1250, y=200, w=360, h=420), T('relogio', x=420, y=230, r=52), T('quadro', x=700, y=170, w=260, h=180),
      T('mesa', x=380, y=800, w=760, cor='#5A3F2A'), P(x=1420, y=1060, h=600, dir=-1, braco='costas', **RA),
      P(x=-120, y=1080, h=560, anda=True, vel=110, braco='segurar', item='<rect x="-6" y="40" width="46" height="34" fill="#EFE3C8" transform="rotate(-10)"/>', pele='#D6A57C', paleto='#57524C', calca='#3A3632', chapeu='coco')],
     cam=cam(1.04, 1.08, (1000, 560), (1080, 560))),
  pl([F('interior', parede='#D8DCD6', lambri='#8A9A94', piso='#6B6458', lambriY=700), T('estante', x=1580, y=900, w=300, h=520),
      T('bancadaLab', x=160, y=760, w=1300, semente=4),
      P(x=560, y=1100, h=520, dir=1, braco='segurar', item='<rect x="-4" y="30" width="16" height="40" rx="6" fill="#7FB069"/>', **dict(OC, **JALECO)),
      P(x=1000, y=1090, h=500, dir=-1, braco='gesto', fala=True, pele='#EBC4A0', cabelo='#8A8178', barba=True, bigode=True, **JALECO),
      P(x=1900, y=1110, h=520, anda=True, vel=-90, braco='segurar', pele='#E1B38A', cabelo='#5A4130', **JALECO)],
     cam=cam(1.06, 1.12, (900, 600), (980, 580)), local=dict(titulo='Instituto Pasteur', sub='Paris'))
], cartao=dict(num='III', titulo='O mata-mosquitos'))

# 41 — Seu nome era Oswaldo Cruz.
bloco(41, [
  pl([F('interior', parede='#E3DCC8', lambri='#5E4A3A', piso='#6B5040'), T('quadro', x=1250, y=120, w=380, h=260), T('estante', x=60, y=1000, w=360, h=640),
      P(x=980, y=1560, h=1300, dir=-1, braco='segurar', **OC)],
     cam=push(1.0, 1.07, (980, 520)), placa=dict(nome='Oswaldo Cruz', funcao='Diretor-geral de Saúde Pública', lado='esq'))])

# 42 — Paulista de São Luiz do Paraitinga, ele tinha voltado da França para dirigir um pequeno laboratório ... Manguinhos ... soro contra a peste.
bloco(42, [
  pl([MAPA([-60, -30, 15, 55], estilo='escuro', destaques={'FRA': '#D9A441', 'BRA': '#D9A441'}, rios=False, rotulos=['FRA', 'BRA'],
           rotas=[dict(pts=[[2.35, 48.85], [-10, 40], [-20, 20], [-30, -5], [-43.2, -22.9]], tracejado=True, de=.3, ate=3.2)],
           marcadores=[dict(ll=[2.35, 48.85], texto='PARIS'), dict(ll=[-43.2, -22.9], texto='RIO DE JANEIRO', lado='esq')])],
     cam=cam(1.0, 1.12, (1000, 520), (900, 640))),
  pl([F('campo', horizonte=600, sol=[1500, 200, 52], chao='#7E9A58'), T('galpao', x=560, y=860, esc=1.1), T('fumaca', x=900, y=560, n=5, cor='#8A8690', esc=.8),
      T('arvore', x=300, y=860, r=60), T('arvore', x=1640, y=870, r=64),
      C(n=5, x0=-200, x1=500, y=930, h=150, semente=31, anda=True, dir=1, sacos=.8, sujo=.3), T('cavalo', x=1500, y=950, esc=.45, anda=True, vel=-55),
      C(n=3, x0=1150, x1=1350, y=900, h=130, semente=32, braco='mix', fala=.9)],
     cam=cam(1.0, 1.05, (900, 560), (1040, 560)), local=dict(titulo='Manguinhos', sub='Instituto Soroterápico')),
  pl([F('interior', parede='#D9D2BE', lambri='#7A8F84', piso='#6B5544', lambriY=700), T('janela', x=1450, y=180, w=300, h=380), T('bancadaLab', x=120, y=780, w=1150, semente=7),
      P(x=820, y=1240, h=860, dir=-1, braco='segurar', item='<rect x="-4" y="30" width="18" height="46" rx="7" fill="#D9A441"/>', **dict(OC, **JALECO)),
      P(x=330, y=1150, h=600, dir=1, braco='aperto', pele='#8A5438', cabelo='#1D1714', **JALECO)],
     cam=push(1.04, 1.12, (800, 600)))])

# 43 — Em março de 1903, ele assumiu a Diretoria-Geral de Saúde Pública e declarou guerra às epidemias.
bloco(43, [
  pl([ns['cidade'](83, postes=[300, 1500]), C(n=12, x0=-60, x1=1980, y=1010, h=200, semente=84, mulheres=.45, criancas=.15, braco='mix', passantes=.25),
      C(n=9, x0=150, x1=1150, y=930, h=170, semente=85, anda=True, dir=1, uniforme=SAN, sinc=True, jx=8, yv=4)],
     cam=dict(z=[1.08, 1.1], c=[[700, 560], [1100, 560]]), papel=dict(sup='Março de 1903', titulo='Guerra às epidemias')),
  pl([F('interior', parede='#E0D6C0', lambri='#5E4A3A', piso='#6B5040'), T('mesa', x=300, y=820, w=1320, cor='#5A3F2A'),
      T('svg', d='<g transform="translate(560 170)"><rect width="800" height="420" fill="#EFE3C8" stroke="#5A3F2A" stroke-width="10"/><path d="M60,300 Q200,120 380,220 T760,140" fill="none" stroke="#7A8F84" stroke-width="8"/><g fill="#C9573A"><circle cx="210" cy="190" r="16"/><circle cx="420" cy="230" r="16"/><circle cx="600" cy="170" r="16"/><circle cx="330" cy="320" r="16"/></g></g>'),
      P(x=1500, y=1180, h=780, dir=-1, braco='apontar', fala=True, **OC),
      C(n=3, x0=260, x1=820, y=1180, h=720, semente=86, dir=1, elite=.9, fala=.4, braco='baixo', jx=40, yv=20)],
     cam=cam(1.02, 1.08, (960, 560), (1040, 520)))])

# 44 — A primeira batalha seria contra a febre amarela. ... ar podre ... mosquito ... Carlos Finlay ... Havana
bloco(44, [
  pl([F('interior', parede='#C9B79A', lambri='#6B4E34', piso='#5C4030'), T('janela', x=1400, y=210, w=300, h=360), T('pacienteCama', x=420, y=920, esc=1.5, pele='#C68A62'),
      P(x=1250, y=1080, h=600, dir=-1, braco='gesto', **MORA), P(x=330, y=1090, h=620, dir=1, braco='segurar', fala=True, pele='#EBC4A0', paleto='#2F2A27', calca='#2F2A27', cabelo='#8A8178', barba=True),
      T('enxame', x=1500, y=420, n=4, raio=120, esc=.3)],
     cam=cam(1.02, 1.08, (860, 600), (900, 580)), p=1.1),
  pl([ns['cidade'](91, ceu='tarde', postes=[400, 1500]), T('miasma', x=960, y=930, n=14, larg=2100, cor='#8E9C6A'),
      C(n=7, x0=-100, x1=1900, y=990, h=190, semente=92, anda=True, braco='cabeca', mulheres=.4), C(n=5, x0=200, x1=1700, y=1040, h=210, semente=93, anda=True, dir=-1, braco='cabeca'),
      T('tom', cor='#4A5A3A', op=.12)],
     cam=dict(z=[1.08, 1.12], c=[[1040, 560], [900, 580]]), p=1.1),
  pl([F('liso', cor='#C9B48E'), T('mosquito', x=960, y=560, esc=4.2, raio=24, semente=3), T('enxame', x=960, y=560, n=6, raio=700, esc=.6, voo=80), T('vinheta', forca=.5)],
     cam=push(1.0, 1.1), chamada=CH('A TEORIA DO|<b>MOSQUITO</b>', 'Carlos Finlay, Cuba'), p=1.3),
  pl([F('interior', parede='#E6D9B8', lambri='#7A5E44', piso='#6B5040'), T('janela', x=300, y=200, w=320, h=400), T('bancadaLab', x=700, y=780, w=900, semente=11),
      P(x=1120, y=1180, h=760, dir=-1, braco='segurar', item='<rect x="-14" y="26" width="34" height="50" rx="6" fill="#DCE8EA" opacity=".85"/>', pele='#EBC4A0', paleto='#3F3B38', calca='#3A3632', cabelo='#D8D2C8', bigode=True, barba=True),
      T('enxame', x=1150, y=700, n=3, raio=40, esc=.22, voo=18)],
     cam=push(1.02, 1.1, (1050, 560)), local=dict(titulo='Havana', sub='Cuba')),
  pl([MAPA([-88, 17, -70, 27], destaques={'CUB': '#D9A441'}, rotulos=['CUB'], marcadores=[dict(ll=[-82.36, 23.13], texto='HAVANA')])],
     cam=cam(1.0, 1.15, (960, 540), (800, 480)), p=.9),
  pl([F('cidade', semente=95, ceu='tarde', casas=False, mata=False), T('casaMadeira', x=150, y=900, w=560, h=260, cor='#C98A5A'),
      T('barril', x=900, y=930, esc=1.3), P(x=820, y=940, h=300, dir=1, braco='segurar', **AG), T('jato', x=880, y=780, dx=120, dy=150, cor='#8FB8C8'),
      T('barril', x=1250, y=930, esc=1.2, cor='#8A6E58'), P(x=1450, y=945, h=300, dir=-1, braco='apontar', **AG2), T('enxame', x=1310, y=700, n=7, raio=160, esc=.25)],
     cam=cam(1.04, 1.08, (960, 600), (1040, 600)))])

# 45 — brigadas mata-mosquitos: entravam nas casas, inspecionavam quintais, esvaziavam caixas d'água, interditavam imóveis.
bloco(45, [
  pl([ns['cidade'](101, postes=[200, 1200]), C(n=6, x0=150, x1=820, y=960, h=200, semente=102, anda=True, dir=1, uniforme=SAN, jx=10, yv=6),
      C(n=10, x0=900, x1=1900, y=1000, h=210, semente=103, mulheres=.5, criancas=.2, braco='mix', passantes=.2)],
     cam=dict(z=[1.08, 1.1], seguir=55, c=[[700, 560], [700, 560]])),
  pl([T('fachada', cor='#D8C3A2', y=1180, vaos=[dict(tipo='janela', x=320, w=260, y=150), dict(tipo='janela', x=1650, w=260, y=150)]),
      T('porta', x=1010, y=1180, w=300, h=640, cor='#5E4632', de=1.1, dentro=P(x=1160, y=1180, h=560, dir=-1, braco='cruzado', expressao='raiva', **MORA)),
      P(x=700, y=1190, h=760, dir=1, braco='aperto', **AG)],
     cam=cam(1.02, 1.07, (900, 560), (960, 560))),
  pl([F('cidade', semente=104, casas=False, mata=False, sol=[1600, 170, 50]), T('casaMadeira', x=100, y=900, w=500, h=260, cor='#B7A07A'),
      T('caixaDagua', x=1150, y=880, esc=.75, cor='#8A9AA4'), T('escada', x=1260, y=900, h=330), P(x=1240, y=690, h=260, dir=-1, braco='segurar', **AG),
      T('jato', x=1150, y=560, dx=-70, dy=330, cor='#8FB8C8', larg=12), T('balde', x=1070, y=900),
      P(x=700, y=930, h=320, dir=1, braco='apontar', **AG2), P(x=420, y=935, h=200, dir=1, crianca=True, camisa='#E4D9C2', pele='#8A5438', calca='#5A5148')],
     cam=cam(1.0, 1.06, (900, 540), (1000, 520))),
  pl([T('fachada', cor='#C9B79A', y=1180, vaos=[dict(tipo='porta', x=980, w=300, aberta=True), dict(tipo='janela', x=330, w=240, y=170)]),
      T('letreiro', x=980, y=430, w=360, h=60, texto='INTERDITADO', cor='#E8C04A'), P(x=1350, y=1190, h=740, dir=-1, braco='aperto', **AG),
      P(x=-150, y=1200, h=700, anda=True, vel=120, braco='ombro', saco=True, **MOR), P(x=-500, y=1200, h=660, anda=True, vel=110, **MORA)],
     cam=cam(1.0, 1.05, (1000, 540), (900, 560)))])

# 46 — tonéis, calhas, vasos, garrafas; petróleo; enxofre e piretro; doentes atrás de telas.
bloco(46, [
  pl([F('cidade', semente=110, casas=False, mata=False, sol=[300, 170, 50]), T('casaMadeira', x=1250, y=900, w=640, h=280, cor='#C9B48E'),
      T('barril', x=380, y=930, esc=1.5), T('vaso', x=760, y=930, esc=1.2), T('svg', d=GARRAFAS), T('balde', x=1000, y=935),
      T('enxame', x=500, y=650, n=8, raio=170, esc=.3), P(x=180, y=960, h=380, dir=1, braco='apontar', **AG)],
     cam=cam(1.04, 1.1, (760, 640), (880, 620))),
  pl([F('liso', cor='#B9A47E'), T('caixaDagua', x=900, y=1240, esc=1.6, cor='#8A9AA4'), T('jato', x=760, y=360, dx=110, dy=250, cor='#3A2E22', larg=18, vel=300),
      P(x=600, y=1180, h=900, dir=1, braco='segurar', item='<rect x="-18" y="28" width="40" height="52" rx="4" fill="#C9573A"/>', **AG),
      T('enxame', x=1200, y=450, n=6, raio=260, esc=.45, voo=120), T('vinheta', forca=.4)],
     cam=push(1.0, 1.08, (900, 560)), chamada=CH('PETRÓLEO NA|<b>CAIXA D\'ÁGUA</b>', 'Para matar as larvas')),
  pl([F('interior', parede='#C9B79A', lambri='#6B4E34', piso='#5C4030'), T('janela', x=1200, y=220, w=300, h=360), T('cama', x=200, y=900),
      T('fumaca', x=700, y=980, n=10, cor='#E2D58A', esc=2.0), T('fumaca', x=1300, y=1000, n=8, cor='#D9CF8A', esc=1.7),
      P(x=1350, y=1150, h=660, dir=-1, braco='erguido', **AG), P(x=900, y=1150, h=640, dir=1, braco='segurar', item='<rect x="-12" y="36" width="30" height="40" rx="4" fill="#8A6E58"/>', **AG2)],
     cam=cam(1.02, 1.08, (960, 600), (960, 560))),
  pl([F('hospital'), T('pacienteCama', x=120, y=900, esc=1.1), T('telaMosquiteiro', x=120, y=900, w=380, h=380),
      T('pacienteCama', x=760, y=900, esc=1.1, pele='#8A5438'), T('telaMosquiteiro', x=760, y=900, w=380, h=380, fase=2),
      T('pacienteCama', x=1400, y=900, esc=1.1, pele='#E1B38A'), T('telaMosquiteiro', x=1400, y=900, w=380, h=380, fase=4),
      P(x=-100, y=1060, h=520, anda=True, vel=100, braco='segurar', vestido='#F4F1EA', chapeu='touca', coque=True, pele='#E1B38A')],
     cam=cam(1.04, 1.08, (900, 560), (1060, 560)))])

# 47 — Os jornais adoravam. Caricaturas: Oswaldo Cruz como general, exército de vassouras e seringas.
VM = [T('vassouraMarcha', x=700 - k * 150, y=960 + (k % 2) * 40, h=320 - (k % 2) * 30, vel=95, tipo='seringa' if k % 3 == 1 else 'vassoura', fase=0) for k in range(9)]
bloco(47, [
  pl([F('liso', cor='#EFE3C8'), T('svg', d='<rect x="140" y="60" width="1640" height="960" fill="none" stroke="#2A2420" stroke-width="6"/><text x="960" y="170" text-anchor="middle" font-family="Fraunces,serif" font-weight="700" font-size="64" fill="#2A2420">O GENERAL MATA-MOSQUITOS</text>'),
      T('svg', d='<g transform="translate(1380 940)"><rect x="-170" y="-90" width="340" height="90" fill="#8A7A64"/><rect x="-190" y="-100" width="380" height="18" fill="#6E604E"/></g>'),
      P(x=1380, y=850, h=560, dir=-1, braco='discursar', expressao='grito', paleto='#2F3D55', camisa='#2F3D55', calca='#E9E4D8', chapeu='kepi', bigode=True, pele='#E1B38A', cabelo='#2A1E18'),
      *VM, T('enxame', x=300, y=420, n=7, raio=180, esc=.4, voo=90), T('tom', cor='#5A4A30', op=.1)],
     cam=cam(1.0, 1.06, (960, 540), (900, 560)))])

# 48 — Mas nas ruas, a desconfiança crescia. Invasores que entravam sem pedir licença.
bloco(48, [
  pl([T('fachada', cor='#D2C2A2', y=1180, vaos=[dict(tipo='porta', x=980, w=300, aberta=True), dict(tipo='janela', x=300, w=240, y=170), dict(tipo='janela', x=1660, w=240, y=170)]),
      C(n=6, x0=420, x1=1560, y=1200, h=640, semente=120, fala=.9, mulheres=.5, braco='mix', jx=40, yv=20, passantes=0),
      P(x=1720, y=1210, h=720, dir=-1, braco='apontar', **AG)],
     cam=cam(1.02, 1.07, (1000, 560), (920, 560))),
  pl([ns['cidade'](121, casas=False, mata=False, sol=False, ceu='nublado'), P(x=880, y=1700, h=1500, dir=1, braco='gesto', fala=True, expressao='raiva', chapeu='palha', **MOR)],
     cam=push(1.0, 1.07, (900, 520)))])

# 49 — os números davam razão a ele: mais de 900 mortes em 1902 ... algumas dezenas em 1904.
bloco(49, [
  pl([F('liso', cor='#1E2534'), T('vinheta', forca=.45),
      T('pictograma', cols=20, rows=5, gx=70, gy=100, y=520, de=2.2, ate=10.5, fim=.05, cor='#E8B347',
        contador=dict(v0=984, v1=48, y=330, tam=120), anos=[[0, '1902'], [5.2, '1903'], [9.0, '1904']], anosY=1040),
      T('svg', d='<text x="960" y="160" text-anchor="middle" font-family="Barlow Condensed,sans-serif" font-weight="700" font-size="44" letter-spacing="6" fill="#F4F1EA" opacity=".85">MORTES POR FEBRE AMARELA NO RIO</text>')],
     cam=dict(z=[1.0, 1.04], c=[[960, 560], [960, 560]], fixa=True))])

# 50 — Mas o mosquito não era o único inimigo. A cidade também estava cheia de ratos.
RT = [T('rato', x=x, y=y, mv=[m, 0], dir=1 if m > 0 else -1, esc=2.4) for x, y, m in ((820, 1000, 900), (760, 1030, 1100), (900, 1060, -1000), (700, 1010, 800), (980, 1040, -900), (640, 1050, 1200))]
bloco(50, [
  pl([ns['noiteC'](131, lampioes=[400], acesos=True), T('svg', d='<g transform="translate(820 1010)"><ellipse cx="0" cy="0" rx="120" ry="26" fill="#1A1714"/><rect x="-110" y="-8" width="220" height="8" fill="#3A3532"/></g>'),
      *RT, T('enxame', x=1500, y=500, n=5, raio=140, esc=.25), NOITE],
     cam=push(1.3, 1.42, (860, 860)))])

# ------------------------------------------------------------------ câmera (v9.1)
# A referência não tem só a deriva lenta da mediana: 58 % dos planos aproximam, 20 % afastam, 14 % têm MERGULHO (zoom > 30 %)
# e 11 % têm TRAVELLING longo (> 500 px). É isso que o olho percebe. Cada plano abaixo tem um movimento claro e eles se alternam.
def mergulho(z0, z1, alvo, c=(960, 540), centralizar=False): return dict(z=[z0, z1], c=[list(c), list(c)], alvo=list(alvo), centralizar=centralizar)
def trav(z, x0, x1, y0=540, y1=None, z1=None): return dict(z=[z, z1 or z * 1.02], c=[[x0, y0], [x1, y1 if y1 is not None else y0]])
CAMS = [
  trav(1.08, 900, 1000, 560, z1=1.14),             # Catete: aproxima andando
  dict(z=[1.3, 1.06], c=[[780, 620], [960, 560]]),  # Pasteur: afasta e revela o laboratório
  mergulho(1.0, 1.14, (980, 380)),                 # close de Oswaldo: aproxima no rosto
  mergulho(1.0, 2.4, (755, 985), (960, 540), True),  # MERGULHO: mapa até o Rio
  trav(1.3, 760, 1160, 560),                      # TRAVELLING longo: Manguinhos
  mergulho(1.0, 1.14, (820, 700)),                 # laboratório: aproxima nas mãos
  trav(1.12, 880, 1040, 560),                     # brigada na rua
  mergulho(1.0, 1.13, (960, 380)),                # mapa da cidade na parede
  dict(z=[1.25, 1.04], c=[[760, 640], [960, 560]]),  # quarto do doente: afasta
  trav(1.15, 850, 1050, 580),                     # miasma
  mergulho(1.0, 1.45, (960, 560)),                # MERGULHO: mosquito
  mergulho(1.02, 1.15, (1150, 700)),              # Finlay: aproxima no frasco
  mergulho(1.0, 2.2, (613, 420), (960, 540), True),  # MERGULHO: mapa até Havana
  trav(1.12, 900, 1020, 600),                     # quintal em Havana
  dict(z=[1.12, 1.14], seguir=60, c=[[700, 560], [700, 560]]),  # brigada: câmera acompanha
  mergulho(1.0, 1.13, (1160, 760)),                # porta: aproxima
  dict(z=[1.3, 1.06], c=[[1080, 600], [960, 560]]),  # escada/caixa d'água: afasta
  trav(1.12, 1020, 900, 560),                     # interditado: para a esquerda
  trav(1.35, 700, 1180, 640),                     # TRAVELLING longo: tonéis e garrafas, rente ao chão
  mergulho(1.0, 1.15, (820, 620)),                # petróleo: aproxima
  dict(z=[1.25, 1.03], c=[[1100, 600], [960, 560]]),  # fumigação: afasta
  trav(1.35, 720, 1200, 600),                     # TRAVELLING longo: camas do hospital
  dict(z=[1.3, 1.18], c=[[760, 620], [1100, 540]]),  # charge: acompanha as vassouras até o general
  mergulho(1.0, 1.13, (980, 700)),                # porta com moradores: aproxima
  mergulho(1.0, 1.16, (900, 420)),                # homem irritado: aproxima no rosto
  dict(z=[1.0, 1.06], c=[[960, 560], [960, 560]], fixa=True),  # pictograma: a ação é o número
  mergulho(1.1, 1.55, (820, 1010)),               # MERGULHO: ratos no bueiro
]
_todos = [q for b in B for q in b['planos']]
assert len(_todos) == len(CAMS), (len(_todos), len(CAMS))
for q, c in zip(_todos, CAMS): q['cam'] = c

# ------------------------------------------------------------------ montagem (mesma conta de durações do montar.py)
SR = 48000; CARD = 4.6; GAP = .5
def ler(fn):
    w = wave.open(fn); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    if w.getnchannels() == 2: a = a.reshape(-1, 2).mean(1)
    if w.getframerate() != SR: raise SystemExit(f'{fn}: taxa {w.getframerate()} (esperado {SR})')
    return a
planos, faixa = [], []
for b in B:
    fn = os.path.join(AQUI, '_tts', f'b{b["fonte"]:03d}.wav')
    if not os.path.exists(fn): fn = os.path.join(AQUI, 'narracao', f'b{b["fonte"]:03d}.wav')
    a = ler(fn); d = len(a) / SR
    if b.get('cartao'):
        p0 = json.loads(json.dumps(b['planos'][0])); p0.pop('p', None); [p0.pop(k, None) for k in ('local', 'placa', 'papel', 'chamada', 'pergunta')]
        p0.update(dur=CARD, cartao=dict(b['cartao'], ate=3.9), transicao='corte'); planos.append(p0); faixa.append(np.zeros(int(SR * CARD), np.float32))
    tot = d + GAP; soma = sum(p.get('p', 1) for p in b['planos'])
    for p in b['planos']:
        q = json.loads(json.dumps(p)); w = q.pop('p', 1); q['dur'] = round(max(2.6, tot * w / soma), 3); planos.append(q)
    real = sum(pp['dur'] for pp in planos[-len(b['planos']):])
    faixa.append(np.concatenate([a, np.zeros(max(0, int(SR * (real - d))), np.float32)]))
voz = np.concatenate(faixa); import soundfile as sf
sf.write(os.path.join(AQUI, '_tts', 'demo-mix.wav'), voz / (np.abs(voz).max() + 1e-9) * .9, SR)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(AQUI, '_tts', 'demo-mix.wav'), '-af', 'loudnorm=I=-14:TP=-1.5:LRA=7', '-ar', '48000', '-c:a', 'pcm_s16le', os.path.join(AQUI, 'demo-mosquitos.wav')], check=True)
rot = dict(titulo='A Revolta da Vacina — demo O mata-mosquitos', fps=30, largura=1920, altura=1080, planos=planos)
json.dump(rot, open(os.path.join(AQUI, 'roteiro-demo-mosquitos.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f'{len(planos)} planos, {sum(p["dur"] for p in planos):.1f} s')
