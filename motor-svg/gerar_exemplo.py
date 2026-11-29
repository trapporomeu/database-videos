"""Gera roteiro.json + roteiro.js do exemplo 'A Revolta da Vacina' (estilo v2).
Vocabulário de planos (como nos vídeos de referência):
  ABERTO  : pessoas pequenas (h 90–170), muito céu/espaço, câmera quase parada
  MÉDIO   : pessoas h 450–650, corpo inteiro
  PRÓXIMO : h 850–1000, pés fora do quadro
Sem legenda corrida nem palavra-chave: só cartão de capítulo, legenda de lugar/nome
(barra dourada) e cartão de papel com data."""
import json
def P(**k): k['t']='pessoa'; return k
def C(**k): k['t']='multidao'; return k
def F(nome,**k): k.update(t='fundo',nome=nome); return k
def cam(z0=1,z1=1.04,c0=(960,540),c1=None): return dict(z=[z0,z1],c=[list(c0),list(c1 or c0)])
NOITE=dict(t='tom',cor='#101318',op=.6); POENTE=dict(t='tom',cor='#2A2422',op=.14)
OC=dict(pele='#E1B38A',paleto='#3F3B38',camisa='#F0ECE4',calca='#3A3632',cabelo='#2A1E18',bigode=True)          # Oswaldo Cruz (genérico)
PP=dict(pele='#EBC4A0',paleto='#2F2A27',camisa='#F0ECE4',calca='#2F2A27',cabelo='#B7AFA6',barba=True,bigode=True,chapeu='cartola')  # Pereira Passos (genérico)
SAN=['#E9E4D8','#E9E4D8','kepi']   # brigada sanitária (uniforme claro)
SOL=['#2F3D55','#E9E4D8','kepi']   # soldados
pl=[]
# ============ I. O RIO DE 1904
pl.append(dict(dur=4.6,cartao=dict(num='I',titulo='O Rio de 1904'),cam=cam(1,1.04),el=[
  F('porto',horizonte=600,semente=12,sol=[1560,220,52]),dict(t='navio',x=1100,y=860,esc=.55,mv=[-60,0]),dict(t='navio',x=300,y=760,esc=.3,mv=[40,0]),
  dict(t='cais',y=900),C(n=7,x0=200,x1=1700,y=935,h=95,semente=2,anda=True,mv=[80,0])]))
pl.append(dict(dur=5.6,local=dict(titulo='Rio de Janeiro',sub='1904'),cam=cam(1,1.03,(960,560),(1000,560)),el=[
  F('cidade',semente=21,horizonte=560,base=640,escCasas=.5,vazios=.18,igreja=[1180,.3],postes=None,sol=[420,170,52]),dict(t='bonde',x=-300,y=760,mv=[1700,0],esc=.4),
  C(n=7,x0=60,x1=1860,y=780,h=78,semente=5,anda=True,mv=[90,0],dir=1),C(n=5,x0=200,x1=1700,y=830,h=86,semente=6,anda=True,mv=[-110,0],dir=-1)]))
pl.append(dict(dur=5,cam=cam(1.02,1.07,(960,600),(900,600)),el=[
  F('cidade',semente=40,casas=False,mata=False,sol=[300,180,50],altCasas=[200,260]),dict(t='cortico',x=-60,y=780,w=2040,h=420),
  C(n=8,x0=120,x1=1800,y=930,h=300,semente=8,braco='mix',mulheres=.5,jx=60,yv=40,sujo=.4),dict(t='rato',x=-60,y=1010,mv=[700,0]),dict(t='rato',x=-180,y=1040,mv=[900,0])]))
pl.append(dict(dur=4.6,cam=cam(1,1.03,(960,540),(930,540)),el=[
  F('cidade',semente=40,casas=False,mata=False,sol=False,nuvens=False),dict(t='fachada',cor='#D2C2A2',y=1180,vaos=[dict(tipo='porta',x=200,w=230,aberta=True),dict(tipo='porta',x=1750,w=230)],varal=120),
  P(x=640,y=1240,h=920,dir=1,pele='#8A5438',camisa='#E4D9C2',calca='#4A4540',cabelo='#1D1714',suspensorio=True,braco='cruzado',cls='balanco'),
  P(x=1300,y=1240,h=880,dir=-1,pele='#EBC4A0',vestido='#556B7E',cabelo='#5A4130',coque=True,braco='cruzado',cls='balanco',fase=1.4)]))
pl.append(dict(dur=5.2,transicao='mergulho',cam=cam(1,1.05,(960,560),(1060,560)),el=[
  F('cidade',ceu='nublado',sol=False,semente=77,altCasas=[260,340],corNuvem='#D8D8D2'),
  C(n=12,x0=0,x1=1900,y=940,h=150,semente=9,anda=True,mv=[60,0],sujo=.3),C(n=8,x0=100,x1=1800,y=1010,h=170,semente=10,braco='mix',sujo=.3),
  dict(t='rato',x=400,y=1040,mv=[500,0]),dict(t='rato',x=1500,y=1060,dir=-1,mv=[-600,0]),dict(t='tom',cor='#2A3030',op=.1)]))
# ============ II. O BOTA-ABAIXO
ruina=[dict(t='parede',x=820,y=780,w=420,h=230,cor='#E4D6BD'),dict(t='parede',x=1340,y=780,w=320,h=190,cor='#BE9D92'),dict(t='parede',x=1700,y=780,w=320,h=250,cor='#BAA6BB'),
  dict(t='entulho',x=780,y=820,w=520),dict(t='entulho',x=1300,y=830,w=420,cor='#B5A083'),dict(t='entulho',x=1680,y=820,w=420),dict(t='poeira',x=900,y=780,n=6,esp=170)]
def ops(xs,y,h,s0=0): return [P(x=x,y=y,h=h,dir=-1,pele=['#8A5438','#C68A62','#6E4029','#A76F4B'][(i+s0)%4],camisa=['#E4D9C2','#C7D1D9','#F0ECE4','#D8CBB0'][(i+s0)%4],calca='#5A5148',chapeu='palha',braco='picareta',fase=i*1.7,suspensorio=i%2==0,sujo=.6) for i,x in enumerate(xs)]
pl.append(dict(dur=4.6,cartao=dict(num='II',titulo='O bota-abaixo'),cam=cam(1,1.04),el=[F('cidade',semente=52,x1=700,casas=False,sol=[1600,200,52]),
  dict(t='casario',y=780,semente=52,x0=-120,x1=760)]+ruina+ops([980,1250,1520,1800],880,130)+[C(n=5,x0=100,x1=640,y=900,h=125,semente=12,dir=1,braco='mix')]))
pl.append(dict(dur=5.6,placa=dict(nome='Pereira Passos',funcao='Prefeito do Rio de Janeiro',lado='dir'),cam=cam(1,1.03,(960,540),(1000,540)),el=[
  F('cidade',semente=52,casas=False,sol=[1600,200,52]),dict(t='casario',y=780,semente=53,x0=-120,x1=600)]+ruina[:4]+[
  P(x=760,y=1020,h=580,dir=1,braco='segurar',item='<rect x="-6" y="40" width="44" height="34" fill="#EFE3C8" transform="rotate(-10)"/>',**PP),
  P(x=420,y=1000,h=540,dir=1,pele='#D6A57C',paleto='#57524C',camisa='#F0ECE4',calca='#4A4540',chapeu='coco',bigode=True,braco='costas')]))
pl.append(dict(dur=5.6,cam=cam(1.02,1.06,(1060,560),(860,560)),el=[F('cidade',semente=61,ceu='tarde',postes=[300,1100,1800]),
  dict(t='carroca',x=1500,y=950,mv=[-900,0],carga=True,esc=.9),
  C(n=9,x0=300,x1=1900,y=940,h=150,semente=63,anda=True,mv=[-560,0],dir=-1,mulheres=.5,braco='mix',sujo=.3),
  C(n=5,x0=500,x1=1800,y=1010,h=175,semente=64,anda=True,mv=[-620,0],dir=-1,mulheres=.5)]))
pl.append(dict(dur=4.6,cam=cam(1,1.04,(960,540),(980,520)),el=[F('cidade',semente=4,casas=False,sol=[1500,180,50]),dict(t='parede',x=-200,y=860,w=900,h=420,cor='#E4D6BD'),
  dict(t='parede',x=1150,y=860,w=900,h=330,cor='#BE9D92'),dict(t='entulho',x=-100,y=900,w=900),dict(t='entulho',x=1200,y=900,w=800,cor='#B5A083'),
  dict(t='trouxa',x=880,y=1080,r=40),dict(t='trouxa',x=1160,y=1090,r=30,cor='#8A6E58'),
  P(x=780,y=1110,h=560,dir=1,pele='#8A5438',vestido='#7A5E54',cabelo='#1D1714',coque=True,braco='cruzado',cls='balanco'),
  P(x=1000,y=1110,h=300,dir=1,pele='#8A5438',camisa='#E4D9C2',calca='#5A5148',cabelo='#1D1714',braco='baixo',cls='balanco',fase=2),
  P(x=1300,y=1120,h=600,dir=-1,pele='#8A5438',camisa='#C7D1D9',calca='#4A4540',chapeu='palha',cabelo='#1D1714',bigode=True,braco='costas',sujo=.4)]))
pl.append(dict(dur=5.6,transicao='mergulho',local=dict(titulo='Avenida Central',sub='Em construção'),cam=cam(1.05,1.0),el=[
  F('cidade',semente=99,altCasas=[300,380],largCasas=[260,340],cores=['#F0E5D6','#E9DCC4','#E4D6BD','#D9C7B0'],telhados=0,lampioes=[180,560,940,1320,1700],postes=None),
  C(n=6,x0=200,x1=1700,y=930,h=130,semente=3,anda=True,mv=[160,0],elite=.7,mulheres=.4)]))
# ============ III. A LEI DA VACINA
pl.append(dict(dur=4.6,cartao=dict(num='III',titulo='A lei da vacina'),cam=cam(1,1.04),el=[F('interior',lambriY=620,lambriH=220),dict(t='janela',x=180,y=220,w=220,h=300),
  dict(t='quadro',x=1300,y=200),dict(t='relogio',x=900,y=200,r=46),dict(t='mesa',x=560,y=820,w=800),
  P(x=820,y=1010,h=520,dir=1,braco='segurar',**OC),P(x=1180,y=1010,h=500,dir=-1,pele='#C68A62',paleto='#57524C',camisa='#F0ECE4',calca='#3A3632',cabelo='#1D1714',braco='cruzado')]))
pl.append(dict(dur=5.6,placa=dict(nome='Oswaldo Cruz',funcao='Diretor-geral de Saúde Pública',lado='esq'),cam=cam(1,1.03,(960,540),(930,540)),el=[
  F('interior',lambriY=640,lambriH=200),dict(t='quadro',x=1220,y=160,w=300,h=190),dict(t='relogio',x=420,y=230,r=56),
  P(x=1100,y=1240,h=920,dir=-1,braco='segurar',item='<rect x="-4" y="40" width="40" height="52" fill="#EFE3C8" transform="rotate(-6)"/>',cls='balanco',**OC)]))
pl.append(dict(dur=5.6,cam=cam(1,1.04,(900,560),(1020,560)),el=[F('cidade',semente=17,postes=[500,1500]),
  C(n=6,x0=-300,x1=500,y=960,h=160,semente=71,anda=True,mv=[1100,0],dir=1,uniforme=SAN),
  C(n=7,x0=700,x1=1850,y=930,h=140,semente=72,braco='mix',dir=-1,mulheres=.4)]))
pl.append(dict(dur=5,cam=cam(1,1.03,(960,540),(1000,540)),el=[F('cidade',semente=17,casas=False,mata=False,nuvens=False,sol=False),
  dict(t='fachada',cor='#E4D6BD',y=1180,vaos=[dict(tipo='porta',x=1180,w=300,aberta=True),dict(tipo='janela',x=260,w=240,y=180),dict(tipo='janela',x=1760,w=240,y=180)]),
  P(x=640,y=1180,h=640,dir=1,uniforme=1,paleto='#E9E4D8',camisa='#E9E4D8',calca='#E9E4D8',chapeu='kepi',pele='#C68A62',bigode=True,braco='apontar'),
  P(x=1130,y=1180,h=620,dir=-1,pele='#6E4029',camisa='#E4D9C2',calca='#4A4540',cabelo='#1D1714',braco='cruzado',suspensorio=True),
  P(x=1260,y=1180,h=560,dir=-1,pele='#6E4029',vestido='#5E8A72',cabelo='#1D1714',coque=True,braco='cruzado')]))
pl.append(dict(dur=5.6,transicao='mergulho',papel=dict(sup='31 de outubro de 1904',titulo='Vacinação contra a varíola se torna obrigatória'),cam=cam(1.04,1.08),el=[
  F('cidade',semente=40,postes=[300,1200]),dict(t='cartaz',x=860,y=520,w=200,h=260),C(n=8,x0=200,x1=1700,y=960,h=150,semente=81,braco='mix',dir=-1,mulheres=.4)]))
pl.append(dict(dur=5,cam=cam(1.02,1.06,(960,560),(960,520)),el=[F('cidade',semente=40,casas=False,mata=False,nuvens=False,sol=False),
  dict(t='fachada',cor='#BE9D92',y=1180,vaos=[dict(tipo='janela',x=200,w=240,y=150),dict(tipo='janela',x=1720,w=240,y=150)]),dict(t='cartaz',x=830,y=250,w=280,h=360),
  C(n=7,x0=380,x1=1540,y=1180,h=600,semente=82,braco='mix',dir=1,mulheres=.4,jx=40,yv=30)]))
# ============ IV. A REVOLTA
noite_c=dict(ceu='poente',sol=[1500,420,60],corSol='#F2C48A',corNuvem='#D9A98A',morro1='#6A5A4A',morro2='#5A5040',coresMata=['#4A4A36','#545A3E'],chao='#A88A68')
barric=[dict(t='trouxa',x=780,y=950,r=50,cor='#7A5A3C'),dict(t='trouxa',x=860,y=960,r=40,cor='#8A6E58'),dict(t='bonde',x=880,y=960,esc=.8,rot=-12,cor='#4E5E4A'),
  dict(t='fogo',x=1010,y=900,esc=.9),dict(t='fumaca',x=1000,y=760,n=7,esc=1.2)]
pl.append(dict(dur=4.6,cartao=dict(num='IV',titulo='A revolta'),cam=cam(1,1.04),el=[F('cidade',semente=33,lampioes=[260,1640],acesos=True,**noite_c)]+barric+[
  C(n=8,x0=120,x1=700,y=980,h=150,semente=13,dir=1,braco='erguido',cls='pular'),C(n=7,x0=1240,x1=1800,y=990,h=150,semente=17,dir=-1,braco='erguido',cls='pular'),POENTE]))
pl.append(dict(dur=5.6,local=dict(titulo='Centro do Rio',sub='Novembro de 1904'),cam=cam(1,1.04,(960,560),(1020,540)),el=[F('cidade',semente=34,lampioes=[400,1500],acesos=True,**noite_c),
  dict(t='fumaca',x=1400,y=640,n=6,esc=1.4),C(n=12,x0=0,x1=1900,y=950,h=150,semente=21,braco='erguido',cls='pular',jx=50),
  C(n=8,x0=100,x1=1800,y=1030,h=180,semente=22,anda=True,mv=[240,0],dir=1),POENTE]))
pl.append(dict(dur=4.6,cam=cam(1.7,1.82,(1000,820),(1000,780)),el=[F('cidade',semente=33,lampioes=[260,1640],acesos=True,**noite_c)]+barric+[POENTE]))
pl.append(dict(dur=5.6,cam=cam(1,1.04,(960,560),(1060,560)),el=[F('cidade',semente=36,lampioes=[700,1500],acesos=True,**noite_c),dict(t='fumaca',x=300,y=640,n=6,esc=1.2),
  C(n=8,x0=-500,x1=700,y=980,h=170,semente=41,anda=True,mv=[600,0],dir=1,uniforme=SOL,fuzil=True,jx=10,yv=8),
  C(n=7,x0=1250,x1=1880,y=960,h=150,semente=42,dir=-1,braco='erguido',cls='pular'),POENTE]))
pl.append(dict(dur=5.6,transicao='mergulho',local=dict(titulo='Praia Vermelha',sub='Escola Militar'),cam=cam(1.03,1.08,(1000,560),(900,560)),el=[
  F('porto',ceu='noite',sol=[1500,180,34],corSol='#E9E6D8',semente=14,agua='#3E5466'),dict(t='chao',y=880,cor='#8A7A5E'),
  C(n=10,x0=1900,x1=500,y=960,h=160,semente=51,anda=True,mv=[-700,0],dir=-1,uniforme=['#E9E4D8','#2F3D55','kepi'],fuzil=True,jx=8,yv=6),NOITE]))
pl.append(dict(dur=4.8,cam=cam(1,1.03),el=[F('cidade',semente=37,ceu='noite',sol=[400,170,30],corSol='#E9E6D8',lampioes=[300,960,1620],acesos=True,corNuvem='#4A5468',morro1='#2E3A40',morro2='#2A3438',coresMata=['#24302C','#2A3630']),
  dict(t='fumaca',x=1200,y=700,n=6,esc=1.2,cor='#2A2A2E'),dict(t='entulho',x=700,y=930,w=300,cor='#5A5048'),NOITE]))
# ============ V. O FIM DA REVOLTA
presos=C(n=9,x0=-200,x1=900,y=930,h=150,semente=81,dir=1,anda=True,mv=[600,0],sujo=.5)
pl.append(dict(dur=4.6,cartao=dict(num='V',titulo='O fim da revolta'),cam=cam(1,1.04),el=[F('porto',ceu='nublado',sol=False,semente=12),dict(t='navio',x=1100,y=850,esc=.7),dict(t='cais',y=880),
  presos,C(n=4,x0=-100,x1=1000,y=960,h=165,semente=83,dir=1,anda=True,mv=[600,0],uniforme=SOL,fuzil=True)]))
pl.append(dict(dur=5.6,papel=dict(sup='16 de novembro de 1904',titulo='Estado de sítio'),cam=cam(1.02,1.06),el=[F('cidade',ceu='nublado',sol=False,semente=44,corNuvem='#D8D8D2'),
  C(n=6,x0=300,x1=1700,y=950,h=160,semente=84,dir=1,uniforme=SOL,fuzil=True,jx=30)]))
pl.append(dict(dur=5,cam=cam(1,1.04,(900,540),(1000,540)),el=[F('porto',ceu='nublado',sol=False,semente=15),dict(t='navio',x=900,y=1000,esc=1.4),dict(t='cais',y=1000),
  C(n=6,x0=-100,x1=900,y=1070,h=420,semente=85,dir=1,anda=True,mv=[300,0],sujo=.6,jx=40,yv=30),
  P(x=1560,y=1100,h=560,dir=-1,uniforme=1,paleto='#2F3D55',camisa='#2F3D55',calca='#E9E4D8',chapeu='kepi',pele='#C68A62',bigode=True,fuzil=True)]))
pl.append(dict(dur=5.6,local=dict(titulo='Rumo ao Acre',sub='Deportados da revolta'),cam=cam(1.02,1.1,(1100,520),(1300,500)),el=[
  F('porto',ceu='nublado',sol=False,semente=16),dict(t='navio',x=800,y=740,esc=.5,mv=[700,0]),dict(t='fumaca',x=930,y=650,n=5,cor='#5A5654',esc=.7)]))
# ============ VI. QUATRO ANOS DEPOIS
fila=C(n=12,x0=120,x1=1180,y=940,h=150,semente=45,dir=1,mulheres=.4,braco='mix',jx=15,yv=10)
posto=[dict(t='sobrado',x=1240,y=930,w=620,h=300,cor='#F0E5D6'),dict(t='letreiro',x=1550,y=660,w=460,h=54,texto='POSTO DE VACINAÇÃO')]
enf=P(x=1360,y=935,h=150,dir=-1,pele='#E1B38A',vestido='#F4F1EA',chapeu='touca',coque=True,braco='segurar')
pl.append(dict(dur=4.6,cartao=dict(num='VI',titulo='Quatro anos depois'),cam=cam(1,1.04),el=[F('cidade',semente=63,casas=False,sol=[320,180,56]),dict(t='casario',y=930,semente=63,x0=-120,x1=1200,h=[180,260])]+posto+[fila,enf]))
pl.append(dict(dur=5.6,local=dict(titulo='Rio de Janeiro',sub='1908'),cam=cam(1,1.04,(900,540),(1000,540)),el=[F('cidade',semente=64,postes=[300,1600])]+[
  C(n=16,x0=-40,x1=1960,y=960,h=300,semente=46,dir=1,mulheres=.35,braco='mix',jx=10,yv=6,fileiras=2),dict(t='corda',xs=[300,700,1100,1500,1900],y=1010,h=110),
  C(n=3,x0=420,x1=900,y=1120,h=380,semente=47,dir=-1,uniforme=SAN,braco='costas')]))
pl.append(dict(dur=5,cam=cam(1,1.03),el=[F('interior',parede='#E9E1CC',lambri='#7A8F84',piso='#6B5544',lambriY=600,lambriH=220),dict(t='relogio',x=1500,y=220,r=50),
  dict(t='mesa',x=560,y=800,w=760,cor='#E9E4D8'),
  P(x=780,y=1240,h=900,dir=1,pele='#E1B38A',vestido='#F4F1EA',chapeu='touca',coque=True,braco='segurar',cabelo='#5A4130',
    item='<rect x="-3" y="40" width="8" height="38" rx="3" fill="#EEF3F5" stroke="#9AA4A8" stroke-width="1.5" transform="rotate(-80)"/>',cls='balanco'),
  P(x=1220,y=1240,h=900,dir=-1,pele='#8A5438',camisa='#E4D9C2',calca='#4A4540',cabelo='#1D1714',bigode=True,braco='segurar',cls='balanco',fase=1.2)]))
pl.append(dict(dur=6.5,cam=cam(1.3,1.0,(1300,640),(960,540)),el=[F('cidade',semente=63,casas=False,sol=[320,180,56],ceu='tarde'),dict(t='casario',y=930,semente=63,x0=-120,x1=1200,h=[180,260])]+posto+[fila,enf]))
for p in pl: p['dur']=round(p['dur']*(1.25 if p.get('cartao') else 1.4),1)   # ritmo medido: plano mediano ~7 s
rot=dict(titulo='A Revolta da Vacina',fps=30,largura=1920,altura=1080,planos=pl)
json.dump(rot,open('roteiro.json','w'),ensure_ascii=False,indent=1)
open('roteiro.js','w').write('window.ROTEIRO='+json.dumps(rot,ensure_ascii=False)+';\n')
print(len(pl),'planos',round(sum(p['dur'] for p in pl),1),'s')
