"""Gera roteiro-demo.json: demonstração de movimentos e da biblioteca ampliada."""
import json
def F(n,**k):k.update(t='fundo',nome=n);return k
def C(**k):k['t']='multidao';return k
def P(**k):k['t']='pessoa';return k
cam=lambda z0=1,z1=1.04,c0=(960,540),c1=None:dict(z=[z0,z1],c=[list(c0),list(c1 or c0)])
SOL=['#2F3D55','#E9E4D8','kepi']
pl=[
 dict(dur=7,cartao=dict(num='I',titulo='Movimento'),cam=cam(),el=[F('campo',horizonte=560,sol=[1500,200,54]),dict(t='matas',y=640,semente=4,r=40),
   C(n=8,x0=-200,x1=900,y=860,h=150,semente=3,anda=True,dir=1,mochilas=.5,sacos=.3),C(n=6,x0=1100,x1=2100,y=930,h=165,semente=4,anda=True,dir=-1,mulheres=.4)]),
 dict(dur=7,local=dict(titulo='Estrada',sub='Andar, correr, pedalar'),cam=cam(1,1.03,(900,540),(1020,540)),el=[F('campo',horizonte=540,semente=7,chao='#9FAE6C'),dict(t='ret',x=-400,y=780,w=2800,h=120,cor='#C79A6A'),
   dict(t='caminhao',x=-200,y=830,esc=.7,vel=60,gente=True),C(n=7,x0=200,x1=1800,y=850,h=140,semente=8,anda=True,dir=1,mochilas=.5),
   C(n=3,x0=300,x1=900,y=880,h=150,semente=9,anda='correr',dir=1,criancas=1),dict(t='bicicleta',x=1300,y=880,esc=.8,vel=90)]),
 dict(dur=7,cam=cam(1,1.05),el=[F('acampamento',semente=3),C(n=10,x0=-600,x1=500,y=900,h=170,semente=11,anda=True,dir=1,uniforme=SOL,fuzil=True,sinc=True,jx=4,yv=4),
   dict(t='cavalo',x=1300,y=930,esc=.55,anda=True,vel=-40,dir=-1,cavaleiro=dict(paleto='#2F3D55',camisa='#2F3D55',calca='#E9E4D8',chapeu='kepi',barba=True,pele='#E1B38A'))]),
 dict(dur=7,transicao='mergulho',cam=cam(1,1.04,(960,560),(1000,560)),el=[F('cava'),
   P(x=600,y=1000,h=330,dir=1,braco='picareta',chapeu='palha',semcamisa=True,sujo=.7,calca='#3F5B7B',pele='#8A5438'),
   P(x=900,y=1010,h=340,dir=-1,braco='pa',chapeu='bone',corChapeu='#B33A3A',sujo=.6,pele='#C68A62',fase=1.2),
   P(x=1250,y=990,h=320,dir=1,anda=True,saco=True,braco='ombro',semcamisa=True,sujo=.6,pele='#6E4029',chapeu='palha'),
   dict(t='escada',x=1600,y=1000,h=420)]),
 dict(dur=7,cam=cam(1,1.03),el=[F('interior',parede='#E3D6BC'),dict(t='relogio',x=960,y=200,r=56),dict(t='quadro',x=1300,y=180),dict(t='estante',x=150,y=860,w=280,h=480),
   P(x=780,y=1200,h=820,dir=1,fala=True,braco='gesto',paleto='#57524C',camisa='#F0ECE4',bigode=True,pele='#E1B38A',cabelo='#402D21'),
   P(x=1180,y=1200,h=800,dir=-1,braco='aperto',camisa='#C7D1D9',pele='#A76F4B',cabelo='#2A1E18',fala=True,fase=2)]),
 dict(dur=7,local=dict(titulo='Rio',sub='Barcos e canoas'),cam=cam(1,1.04,(960,540),(1060,540)),el=[F('floresta',rio=260,horizonte=440),
   dict(t='vapor',x=200,y=780,esc=.6,vel=40),dict(t='canoa',x=1200,y=860,esc=1.1,vel=-25),dict(t='passaros',x=1300,y=160,n=6)]),
 dict(dur=7,cam=cam(1,1.04),el=[F('vila',semente=5),dict(t='carro',x=-300,y=840,esc=.8,vel=220),C(n=6,x0=100,x1=1800,y=760,h=120,semente=12,anda=True,dir=-1,mulheres=.5,criancas=.3),
   P(x=1400,y=760,h=120,dir=-1,braco='aperto',camisa='#E4D9C2',pele='#E1B38A',cabelo='#B7AFA6'),P(x=1350,y=760,h=120,dir=1,braco='aperto',vestido='#4F6E9A',coque=True,pele='#8A5438')]),
 dict(dur=7,papel=dict(sup='Infográfico',titulo='249 pessoas contaminadas'),cam=cam(1,1.02),el=[F('liso',cor='#2A3346'),dict(t='grade',x=150,y=420,cols=24,rows=7,gx=70,gy=84,destaques=[40,77,101,130,151])]),
 dict(dur=7,cam=cam(1,1.06,(900,500),(1000,560)),el=[F('mapa'),dict(t='terra',semente=7,cx=700,cy=520,r=330,cor='#E3A866'),dict(t='terra',semente=9,cx=1400,cy=420,r=200,cor='#B9A6C9'),
   dict(t='rota',pontos=[[700,520],[1100,380],[1400,420]]),dict(t='marcador',x=700,y=520,texto='ORIGEM',lado='esq'),dict(t='marcador',x=1400,y=420,texto='DESTINO')]),
 dict(dur=7,cartao=dict(num='II',titulo='Noite'),cam=cam(1,1.03),el=[F('noite'),C(n=6,x0=200,x1=1700,y=900,h=150,semente=21,anda=True,dir=1),dict(t='fogueira',x=960,y=1000,panela=True)])
]
rot=dict(titulo='Demonstração de movimentos',fps=30,planos=pl)
json.dump(rot,open('roteiro-demo.json','w'),ensure_ascii=False,indent=1)
open('roteiro-demo.js','w').write('window.ROTEIRO_DEMO='+json.dumps(rot,ensure_ascii=False)+';\n')
print(len(pl),'planos',sum(p['dur'] for p in pl),'s')
