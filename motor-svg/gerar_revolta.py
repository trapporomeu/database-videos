"""Vídeo completo: A Revolta da Vacina (Curva de Nível).
Cada BLOCO = um trecho da narração + os planos que o cobrem (peso 'p' divide o tempo do áudio).
O montar.py gera o áudio (ou usa áudios prontos em narracao/), mede as durações e escreve roteiro-revolta.json."""
import json
def F(n,**k):k.update(t='fundo',nome=n);return k
def C(**k):k['t']='multidao';return k
def P(**k):k['t']='pessoa';return k
def T(t,**k):k['t']=t;return k
def cam(z0=1,z1=1.04,c0=(960,540),c1=None):return dict(z=[z0,z1],c=[list(c0),list(c1 or c0)])
def pl(el,p=1,**k):d=dict(el=el,p=p);d.update(k);return d
NOITE=T('tom',cor='#101318',op=.55); POENTE=T('tom',cor='#2A2422',op=.14); SEPIA=T('tom',cor='#3A2A18',op=.12)
SOL=['#2F3D55','#E9E4D8','kepi']; SAN=['#E9E4D8','#E9E4D8','kepi']; CAD=['#E3DED0','#2F3D55','kepi']
OC=dict(pele='#E1B38A',paleto='#3F3B38',camisa='#F0ECE4',calca='#3A3632',cabelo='#2A1E18',bigode=True)
PP=dict(pele='#EBC4A0',paleto='#2F2A27',camisa='#F0ECE4',calca='#2F2A27',cabelo='#B7AFA6',barba=True,bigode=True,chapeu='cartola')
RA=dict(pele='#EBC4A0',paleto='#2F2A27',camisa='#F0ECE4',calca='#2F2A27',cabelo='#8A8178',careca=True,bigode=True,barba=True)
LS=dict(pele='#D6A57C',paleto='#2F3D55',camisa='#F0ECE4',calca='#2F3D55',cabelo='#2A1E18',bigode=True)
PRETA=dict(pele='#6E4029',camisa='#E4D9C2',calca='#4A4540',cabelo='#1D1714',suspensorio=True,chapeu='palha')
cidade=lambda s=21,**k:F('cidade',semente=s,**k)
noiteC=lambda s=31,**k:F('noite',semente=s,**k)
B=[]  # (texto, [planos], cabeçalho opcional)
def bloco(texto,planos,**cab):B.append(dict(texto=texto,planos=planos,**cab))
# ---------------------------------------------------------------- ABERTURA
bloco("Em novembro de mil novecentos e quatro, o centro do Rio de Janeiro passou noites inteiras no escuro.",[
  pl([noiteC(33,lampioes=[]),T('lampiaoQuebrado',x=420,y=840,inclina=-10),T('lampiaoQuebrado',x=1180,y=850,inclina=6),T('fumaca',x=1500,y=700,n=6,cor='#2A2A2E',esc=1.2)],cam=cam(1.06,1.0))])
bloco("Os lampiões das ruas tinham sido quebrados, um por um. Bondes estavam tombados no meio das avenidas, alguns ainda em chamas. Os trilhos tinham sido arrancados do chão.",[
  pl([noiteC(34,lampioes=[]),T('lampiaoQuebrado',x=700,y=900,inclina=-14,esc=1.6),C(n=5,x0=200,x1=1700,y=960,h=150,semente=2,braco='arremessar',dir=-1),NOITE],cam=cam(1,1.04,(900,560),(980,560))),
  pl([noiteC(35,lampioes=[]),T('bonde',x=720,y=960,rot=-12,esc=.9,cor='#4E5E4A'),T('fogo',x=900,y=900,esc=.8),T('fumaca',x=880,y=760,n=7,esc=1.3),NOITE],cam=cam(1.3,1.38,(900,760),(900,720))),
  pl([noiteC(36,lampioes=[]),T('trilhos',x=0,y=980,arrancado=700),C(n=4,x0=500,x1=1300,y=990,h=170,semente=5,braco='picareta',dir=1,sujo=.4),NOITE],cam=cam(1,1.05,(960,620),(960,600)))])
bloco("Nas esquinas, homens e mulheres empilhavam paralelepípedos, carroças e sacos de areia para fechar as ruas.",[
  pl([noiteC(37,lampioes=[300]),T('barricada',x=620,y=980,w=700,semente=4),C(n=6,x0=500,x1=1400,y=1010,h=180,semente=7,mulheres=.4,braco='mix',sujo=.3),
      P(x=1500,y=1000,h=190,dir=-1,anda=True,saco=True,braco='ombro',**PRETA),NOITE],cam=cam(1.02,1.06))])
bloco("Do outro lado, a polícia, a cavalaria e o Exército.",[
  pl([noiteC(38,lampioes=[400,1500]),C(n=9,x0=1900,x1=900,y=980,h=170,semente=9,anda=True,dir=-1,uniforme=SOL,fuzil=True,sinc=True,jx=6,yv=4),
      T('cavalo',x=600,y=1000,esc=.5,anda=True,vel=-60,cavaleiro=dict(paleto='#2F3D55',camisa='#2F3D55',calca='#E9E4D8',chapeu='kepi',bigode=True,pele='#C68A62')),NOITE],cam=cam(1,1.04,(1000,560),(900,560)))])
bloco("O motivo, pelo menos o motivo que estava escrito nos jornais, era uma vacina.",[
  pl([F('interior',parede='#D8CCB2'),T('mesa',x=360,y=760,w=1200,cor='#6B4E34'),T('jornal',x=700,y=330,nome='A NOTÍCIA',manchete='A VACINA OBRIGATÓRIA',rot=-3,esc=1.3),SEPIA],cam=cam(1.05,1.12,(960,560),(960,520)))])
bloco("Mas para entender por que a capital do Brasil virou um campo de batalha por causa de uma agulha, a gente precisa voltar alguns anos.",[
  pl([T('bracoVacina',x=1000,y=560,esc=1,pele='#C68A62'),F('liso',cor='#C9B48E')][::-1],cam=cam(1,1.05)),
  pl([noiteC(39,lampioes=[300,960,1620]),T('fumaca',x=900,y=700,n=6,esc=1.3,cor='#2A2A2E'),NOITE],cam=cam(1.0,1.15,(960,540),(960,480)),transicao='mergulho')])
# ---------------------------------------------------------------- I
bloco("No começo do século vinte, o Rio de Janeiro era a capital da República e a maior cidade do país.",[
  pl([F('baia',semente=21,sol=[400,190,54]),T('navio',x=600,y=820,esc=.45,mv=[60,0]),T('navio',x=1200,y=760,esc=.3,mv=[-40,0]),T('passaros',x=900,y=200,n=5)],cam=cam(1,1.04)),
  pl([cidade(21,horizonte=560,base=640,escCasas=.5,vazios=.15,igreja=[1180,.3],sol=[420,170,52]),T('bonde',x=-300,y=760,mv=[1500,0],esc=.4),
      C(n=7,x0=60,x1=1860,y=780,h=80,semente=5,anda=True,dir=1),C(n=5,x0=200,x1=1700,y=830,h=88,semente=6,anda=True,dir=-1)],cam=cam(1,1.03))],
  cartao=dict(num='I',titulo='A cidade doente'),local=dict(titulo='Rio de Janeiro',sub='1902'))
bloco("Era também uma das cidades mais insalubres do mundo.",[
  pl([cidade(77,ceu='nublado',sol=False,altCasas=[260,340],corNuvem='#D8D8D2'),C(n=10,x0=0,x1=1900,y=940,h=150,semente=9,anda=True,dir=1,sujo=.3),T('rato',x=400,y=1040,mv=[500,0]),T('rato',x=1500,y=1060,dir=-1,mv=[-600,0]),T('tom',cor='#2A3030',op=.1)],cam=cam(1,1.05))])
bloco("O centro era um emaranhado de ruas estreitas, sobrados antigos e cortiços, onde famílias inteiras dividiam um único cômodo, sem água encanada e sem esgoto.",[
  pl([cidade(40,casas=False,mata=False,sol=[300,180,50]),T('cortico',x=-60,y=780,w=2040,h=420),C(n=8,x0=120,x1=1800,y=930,h=300,semente=8,braco='mix',mulheres=.5,jx=60,yv=40,sujo=.4,criancas=.2)],cam=cam(1.02,1.06)),
  pl([F('interior',parede='#C9B79A',lambri='#6B4E34',piso='#5C4030'),T('rede',x=200,y=700),T('cama',x=1300,y=900),T('fogueira',x=900,y=960,panela=True,esc=.6),
      P(x=700,y=1060,h=420,dir=1,vestido='#7A5E54',coque=True,pele='#8A5438',braco='segurar'),P(x=1100,y=1060,h=260,dir=-1,crianca=True,camisa='#E4D9C2',pele='#8A5438',calca='#5A5148'),P(x=1500,y=1060,h=440,dir=-1,sentado=True,**PRETA)],cam=cam(1,1.03))])
bloco("Navios estrangeiros evitavam o porto. Muitos preferiam seguir viagem direto para Buenos Aires.",[
  pl([F('baia',semente=22,sol=[1500,200,50],paoX=1600),T('navio',x=300,y=780,esc=.6,mv=[700,0]),T('fumaca',x=480,y=690,n=5,cor='#5A5654',esc=.7)],cam=cam(1,1.04,(900,540),(1060,540))),
  pl([F('mapa'),T('mapaBrasil',x=360,y=40,k=24,acre=False,marcadores=[dict(ll=[-43.2,-22.9],texto='RIO DE JANEIRO')]),
      T('rota',pontos=[[1070,780],[1000,980],[800,1060]],curva=40),T('marcador',x=800,y=1060,texto='BUENOS AIRES',lado='esq')],cam=cam(1,1.06,(900,560),(900,640)))])
bloco("O motivo eram as doenças.",[
  pl([F('hospital'),T('pacienteCama',x=160,y=900,marcas=True),T('pacienteCama',x=760,y=900,pele='#8A5438',cor='#C9B79A'),T('pacienteCama',x=1360,y=900,marcas=True,pele='#E1B38A')],cam=cam(1,1.04))])
bloco("A febre amarela matava todos os verões. A peste bubônica chegava com os ratos dos navios. E a varíola voltava em ondas, deixando cicatrizes em quem sobrevivia.",[
  pl([F('grade0',cor='#2A3346') if False else F('liso',cor='#2A3346'),T('grade',x=230,y=330,cols=21,rows=7,gx=70,gy=88,destaques=list(range(0,147,4)))],cam=cam(1,1.02),papel=dict(sup='Rio de Janeiro',titulo='Febre amarela · Peste · Varíola')),
  pl([F('porto',semente=12,ceu='nublado',sol=False),T('cais',y=900),T('navio',x=900,y=900,esc=1.1),T('rato',x=900,y=900,mv=[-700,60]),T('rato',x=1000,y=905,mv=[-900,80]),T('rato',x=1100,y=902,mv=[-800,70])],cam=cam(1.05,1.1,(800,700),(700,720))),
  pl([F('hospital'),T('pacienteCama',x=400,y=1000,marcas=True,esc=1.6,pele='#C68A62'),P(x=1400,y=1200,h=820,dir=-1,vestido='#F4F1EA',chapeu='touca',coque=True,pele='#E1B38A',braco='segurar')],cam=cam(1.04,1.1,(900,560),(860,560)))])
bloco("Em mil novecentos e dois, um novo presidente tomou posse com uma promessa: sanear e modernizar a capital. O nome dele era Rodrigues Alves.",[
  pl([cidade(60,horizonte=520,base=700,casas=False,sol=[1500,200,54]),T('palacio',x=520,y=760,w=900),T('mastro',x=470,y=760),C(n=8,x0=200,x1=1700,y=900,h=120,semente=13,dir=1,elite=.6,mulheres=.3)],cam=cam(1,1.04)),
  pl([F('interior',parede='#D9C9A8',lambri='#5A3A26',piso='#4A3020'),T('quadro',x=1300,y=180),T('bandeira',x=300,y=300,esc=1.3),
      P(x=980,y=1220,h=860,dir=-1,braco='costas',cls='balanco',**RA)],cam=cam(1,1.03),placa=dict(nome='Rodrigues Alves',funcao='Presidente da República (1902–1906)',lado='esq'))])
# ---------------------------------------------------------------- II
ruinas=[T('parede',x=820,y=780,w=420,h=230,cor='#E4D6BD'),T('parede',x=1340,y=780,w=320,h=190,cor='#BE9D92'),T('parede',x=1700,y=780,w=320,h=250,cor='#BAA6BB'),
  T('entulho',x=780,y=820,w=520),T('entulho',x=1300,y=830,w=420,cor='#B5A083'),T('entulho',x=1680,y=820,w=420),T('poeira',x=900,y=780,n=6,esp=170)]
def ops(xs,y,h,s0=0):return [P(x=x,y=y,h=h,dir=-1,pele=['#8A5438','#C68A62','#6E4029','#A76F4B'][(i+s0)%4],camisa=['#E4D9C2','#C7D1D9','#F0ECE4','#D8CBB0'][(i+s0)%4],calca='#5A5148',chapeu='palha',braco='picareta',fase=i*1.7,suspensorio=i%2==0,sujo=.6) for i,x in enumerate(xs)]
bloco("Para a reforma da cidade, Rodrigues Alves escolheu o engenheiro Pereira Passos como prefeito.",[
  pl([cidade(52,casas=False,sol=[1600,200,52]),T('casario',y=780,semente=53,x0=-120,x1=600)]+ruinas[:4]+[P(x=760,y=1020,h=580,dir=1,braco='segurar',item='<rect x="-6" y="40" width="44" height="34" fill="#EFE3C8" transform="rotate(-10)"/>',**PP)],
     cam=cam(1,1.03),placa=dict(nome='Pereira Passos',funcao='Prefeito do Rio de Janeiro',lado='dir'))],cartao=dict(num='II',titulo='O bota-abaixo'))
bloco("Passos tinha um plano inspirado em Paris: abrir avenidas largas, alargar ruas e derrubar tudo o que estivesse no caminho.",[
  pl([F('interior',parede='#DCCFB4'),T('mesa',x=360,y=700,w=1200,cor='#6B4E34'),T('svg',d='<g transform="translate(560 520) rotate(-2)"><rect width="800" height="180" fill="#EFE3C8"/>'+''.join(f'<rect x="{30+i*70}" y="{20+(i%3)*30}" width="{50+(i%2)*20}" height="{40+(i%3)*20}" fill="#C9B48E"/>' for i in range(11))+'<rect x="0" y="80" width="800" height="26" fill="#B33A3A" opacity=".8"/><rect x="380" y="0" width="22" height="180" fill="#B33A3A" opacity=".8"/></g>'),
      P(x=420,y=1200,h=820,dir=1,braco='apontar',**PP)],cam=cam(1,1.04,(960,560),(1000,600))),
  pl([cidade(99,altCasas=[300,380],largCasas=[260,340],cores=['#F0E5D6','#E9DCC4','#E4D6BD','#D9C7B0'],telhados=0,lampioes=[180,560,940,1320,1700]),C(n=6,x0=200,x1=1700,y=930,h=130,semente=3,anda=True,dir=1,elite=.7,mulheres=.4)],cam=cam(1.05,1.0),local=dict(titulo='Paris',sub='Modelo da reforma'))])
bloco("E foi exatamente o que aconteceu.",[
  pl([cidade(52,x1=700,casas=False,sol=[1600,200,52]),T('casario',y=780,semente=52,x0=-120,x1=760)]+ruinas+ops([980,1250,1520,1800],880,130),cam=cam(1,1.04))])
bloco("Em poucos anos, centenas de prédios vieram abaixo. Os cortiços foram demolidos, e quem morava neles teve que sair.",[
  pl([cidade(4,casas=False,sol=[1500,180,50]),T('parede',x=-200,y=860,w=900,h=420,cor='#E4D6BD'),T('parede',x=1150,y=860,w=900,h=330,cor='#BE9D92'),T('entulho',x=-100,y=900,w=900),T('entulho',x=1200,y=900,w=800,cor='#B5A083'),T('poeira',x=300,y=820,n=6,esp=230)]+ops([560,1020,1460],1080,520),cam=cam(1,1.04)),
  pl([cidade(61,ceu='tarde',postes=[300,1100,1800]),T('carroca',x=1500,y=950,mv=[-700,0],carga=True,esc=.9),C(n=9,x0=300,x1=1900,y=940,h=150,semente=63,anda=True,dir=-1,mulheres=.5,braco='mix',sujo=.3,criancas=.2),C(n=5,x0=500,x1=1800,y=1010,h=175,semente=64,anda=True,dir=-1,mulheres=.5,sacos=.4)],cam=cam(1.02,1.06,(1060,560),(860,560)))])
bloco('A população chamou a reforma de "bota-abaixo".',[
  pl([F('interior',parede='#D8CCB2'),T('mesa',x=360,y=760,w=1200,cor='#6B4E34'),T('jornal',x=760,y=300,nome='GAZETA',manchete='O BOTA-ABAIXO',rot=3,esc=1.3),SEPIA],cam=cam(1.04,1.12,(960,560),(980,520)))])
bloco("Sem ter para onde ir, muitas famílias pobres subiram os morros ao redor do centro, ou foram para os subúrbios, cada vez mais longe do trabalho.",[
  pl([cidade(70,casas=False,mata=False,horizonte=640,base=980,amp=320,morro1='#7D8967',morro2='#6E875A',sol=[300,170,50]),
      T('svg',d=''.join(f'<g transform="translate({600+i*90} {700-((i*37)%5)*40-i*20})"><rect x="0" y="-60" width="80" height="60" fill="{["#B89463","#A88A6A","#C9A97A","#8A7A62"][i%4]}"/><polygon points="-6,-60 40,-90 86,-60" fill="#7A6A5A"/><rect x="30" y="-36" width="18" height="36" fill="#4A3326"/></g>' for i in range(9))),
      C(n=6,x0=100,x1=700,y=1010,h=150,semente=71,anda=True,dir=1,mulheres=.5,sacos=.5,criancas=.2)],cam=cam(1,1.05,(900,620),(1000,560)))])
bloco("No lugar das casas antigas surgiu a Avenida Central, com prédios elegantes, calçadas largas e iluminação moderna.",[
  pl([cidade(99,altCasas=[320,400],largCasas=[260,340],cores=['#F0E5D6','#E9DCC4','#E4D6BD','#D9C7B0'],telhados=0,lampioes=[180,560,940,1320,1700],sol=[1500,180,54]),
      T('arvore',x=380,y=900,r=50),T('arvore',x=1140,y=900,r=50),C(n=8,x0=100,x1=1800,y=930,h=130,semente=17,anda=True,elite=.8,mulheres=.5),T('carroca',x=-200,y=960,mv=[800,0],esc=.7)],cam=cam(1.04,1.0),local=dict(titulo='Avenida Central',sub='Hoje, Avenida Rio Branco'))])
bloco("A cidade ficava mais bonita. Mas, para boa parte do povo, ficava também mais cara e mais hostil.",[
  pl([cidade(99,altCasas=[320,400],largCasas=[260,340],cores=['#F0E5D6','#E9DCC4','#E4D6BD','#D9C7B0'],telhados=0,lampioes=[180,560,940,1320,1700],casas=True,mata=False,nuvens=False,sol=False),
      C(n=4,x0=300,x1=900,y=1120,h=560,semente=22,elite=1,mulheres=.5,anda=True,dir=1),P(x=1500,y=1160,h=620,dir=-1,braco='cruzado',**PRETA)],cam=cam(1,1.03))])
# ---------------------------------------------------------------- III
bloco("Para cuidar da saúde, o presidente chamou um médico jovem, de apenas trinta anos, que tinha estudado no Instituto Pasteur, em Paris.",[
  pl([F('interior',parede='#E3DCC8',lambri='#7A8F84',piso='#8A6A4A'),T('estante',x=120,y=860,w=300,h=480),T('mesa',x=700,y=780,w=700,cor='#E9E4D8'),
      T('svg',d='<g transform="translate(820 740)"><rect x="0" y="-60" width="20" height="60" fill="#9DB4BE" opacity=".8"/><rect x="40" y="-80" width="24" height="80" fill="#C9DDE0" opacity=".8"/><circle cx="140" cy="-30" r="30" fill="#9DB4BE" opacity=".7"/><rect x="200" y="-120" width="16" height="120" fill="#3A3532"/><rect x="180" y="-140" width="56" height="26" fill="#3A3532"/></g>'),
      P(x=1500,y=1100,h=620,dir=-1,braco='segurar',cls='balanco',**OC)],cam=cam(1,1.04))],cartao=dict(num='III',titulo='O general mata-mosquitos'))
bloco("Seu nome era Oswaldo Cruz.",[
  pl([F('interior',parede='#E3DCC8',lambri='#7A8F84',piso='#8A6A4A'),T('quadro',x=1220,y=160,w=300,h=190),T('relogio',x=420,y=230,r=56),P(x=1100,y=1240,h=920,dir=-1,braco='cruzado',cls='balanco',fala=False,**OC)],
     cam=cam(1,1.03),placa=dict(nome='Oswaldo Cruz',funcao='Diretor-geral de Saúde Pública',lado='esq'))])
bloco("Em março de mil novecentos e três, ele assumiu a Diretoria-Geral de Saúde Pública e declarou guerra às epidemias.",[
  pl([cidade(17,postes=[500,1500]),T('loja',x=760,y=760,w=420,texto='SAÚDE PÚBLICA',toldo='#3F6A4A'),C(n=7,x0=-400,x1=500,y=960,h=160,semente=71,anda=True,dir=1,uniforme=SAN,sinc=True)],cam=cam(1,1.04),papel=dict(sup='Março de 1903',titulo='Guerra às epidemias'))])
bloco("Contra a febre amarela, criou as brigadas mata-mosquitos: agentes uniformizados que entravam nas casas, inspecionavam quintais, esvaziavam caixas d'água e, quando achavam necessário, interditavam imóveis.",[
  pl([cidade(18,postes=[400,1300]),C(n=6,x0=-500,x1=400,y=960,h=160,semente=72,anda=True,dir=1,uniforme=SAN,sinc=True),C(n=6,x0=900,x1=1850,y=930,h=140,semente=73,braco='mix',dir=-1,mulheres=.4)],cam=cam(1,1.04,(900,560),(1020,560))),
  pl([T('fachada',cor='#E4D6BD',y=1180,vaos=[dict(tipo='porta',x=1180,w=300,aberta=True),dict(tipo='janela',x=260,w=240,y=180),dict(tipo='janela',x=1760,w=240,y=180)]),
      P(x=640,y=1180,h=640,dir=1,paleto='#E9E4D8',camisa='#E9E4D8',calca='#E9E4D8',chapeu='kepi',pele='#C68A62',bigode=True,braco='apontar'),
      P(x=1130,y=1180,h=620,dir=-1,braco='cruzado',**PRETA),P(x=1260,y=1180,h=560,dir=-1,vestido='#5E8A72',coque=True,pele='#6E4029',cabelo='#1D1714',braco='cruzado')],cam=cam(1,1.03)),
  pl([cidade(19,casas=False,mata=False,sol=[1500,170,50]),T('casaMadeira',x=200,y=880,w=420,h=230,cor='#C9B48E'),T('caixaDagua',x=1300,y=880,esc=.6,cor='#8A9AA4'),
      P(x=1100,y=900,h=260,dir=1,paleto='#E9E4D8',camisa='#E9E4D8',calca='#E9E4D8',chapeu='kepi',braco='segurar'),T('balde',x=1180,y=905),T('escada',x=1240,y=900,h=300),
      P(x=760,y=920,h=250,dir=-1,paleto='#E9E4D8',camisa='#E9E4D8',calca='#E9E4D8',chapeu='kepi',braco='apontar'),T('letreiro',x=420,y=720,w=260,h=44,texto='INTERDITADO',cor='#E8C04A')],cam=cam(1,1.04))])
bloco("Contra a peste, começou uma caçada aos ratos. O governo passou a pagar por cada rato entregue.",[
  pl([cidade(20,casas=False,mata=False,nuvens=False,sol=False,altCasas=[240,300]),T('fachada',cor='#C9B48E',y=1180,vaos=[dict(tipo='porta',x=300,w=260),dict(tipo='porta',x=1600,w=260)]),
      T('gaiola',x=960,y=900,n=4,esc=2.2),T('rato',x=-100,y=1060,mv=[900,0]),T('rato',x=-260,y=1080,mv=[1000,0]),T('rato',x=2000,y=1050,mv=[-800,0])],cam=cam(1,1.06)),
  pl([cidade(21,postes=[300,1600]),T('mesa',x=760,y=840,w=420,cor='#6B4E34'),P(x=1100,y=960,h=280,dir=-1,paleto='#3F3B38',camisa='#F0ECE4',calca='#3A3632',bigode=True,braco='segurar'),
      C(n=6,x0=100,x1=700,y=970,h=270,semente=31,dir=1,braco='segurar',jx=10,yv=6,sujo=.4),T('gaiola',x=900,y=840,n=3,esc=.8)],cam=cam(1,1.04))])
bloco("E o resultado foi um comércio inesperado: teve gente que começou a criar ratos só para vender ao governo.",[
  pl([F('interior',parede='#B8A88A',lambri='#5A3F2A',piso='#4A3020'),T('gaiola',x=500,y=900,n=4,esc=2),T('gaiola',x=1000,y=900,n=3,esc=2),T('gaiola',x=750,y=660,n=4,esc=2),
      P(x=1500,y=1120,h=600,dir=-1,braco='segurar',fala=True,camisa='#C9B79A',calca='#4A4540',pele='#A76F4B',chapeu='palha',bigode=True)],cam=cam(1,1.04,(900,560),(1000,560)))])
bloco("Os jornais adoravam. As caricaturas mostravam Oswaldo Cruz como um general, comandando um exército de vassouras e seringas.",[
  pl([F('liso',cor='#EFE3C8'),T('svg',d='<rect x="300" y="80" width="1320" height="900" fill="none" stroke="#2A2420" stroke-width="6"/><text x="960" y="170" text-anchor="middle" font-family="Fraunces,serif" font-weight="700" font-size="64" fill="#2A2420">O GENERAL MATA-MOSQUITOS</text>'),
      P(x=960,y=900,h=560,dir=1,paleto='#2F3D55',camisa='#2F3D55',calca='#E9E4D8',chapeu='kepi',braco='apontar',bigode=True,pele='#E1B38A',cabelo='#2A1E18'),
      C(n=6,x0=420,x1=780,y=920,h=220,semente=40,dir=1,anda=True,uniforme=SAN,sinc=True,vel=0),T('tom',cor='#5A4A30',op=.12)],cam=cam(1.02,1.08))])
bloco("Mas nas ruas, a desconfiança crescia. Para muita gente, os agentes da saúde eram invasores que entravam sem pedir licença.",[
  pl([cidade(23,postes=[400,1500]),C(n=5,x0=-400,x1=300,y=960,h=160,semente=74,anda=True,dir=1,uniforme=SAN,sinc=True),C(n=9,x0=700,x1=1850,y=930,h=150,semente=75,braco='cruzado',dir=-1,mulheres=.4,fala=.5)],cam=cam(1,1.05,(1100,560),(900,560))),
  pl([T('fachada',cor='#BE9D92',y=1180,vaos=[dict(tipo='janela',x=600,w=240,y=150),dict(tipo='janela',x=1400,w=240,y=150)]),C(n=6,x0=380,x1=1540,y=1180,h=600,semente=76,braco='mix',dir=1,mulheres=.4,fala=.6,jx=40,yv=30)],cam=cam(1.02,1.06))])
# ---------------------------------------------------------------- IV
bloco("Em mil novecentos e quatro, a varíola explodiu.",[
  pl([F('hospital'),T('pacienteCama',x=100,y=880,marcas=True),T('pacienteCama',x=560,y=880,marcas=True,pele='#8A5438'),T('pacienteCama',x=1020,y=880,marcas=True,pele='#E1B38A'),T('pacienteCama',x=1480,y=880,marcas=True,pele='#A76F4B'),
      P(x=900,y=1000,h=300,dir=-1,vestido='#F4F1EA',chapeu='touca',coque=True,pele='#E1B38A',anda=True)],cam=cam(1,1.04))],cartao=dict(num='IV',titulo='A lei'))
bloco("Só naquele ano, cerca de três mil e quinhentas pessoas morreram da doença no Rio de Janeiro.",[
  pl([F('liso',cor='#2A3346'),T('grade',x=230,y=330,cols=21,rows=7,gx=70,gy=88,destaques=list(range(0,147,2)))],cam=cam(1,1.02),papel=dict(sup='Varíola no Rio · 1904',titulo='Cerca de 3.500 mortos')),
  pl([F('campo',horizonte=620,ceu='nublado',sol=False,chao='#8A9A66'),T('cruzes',x=200,y=900,n=16,esp=100,semente=3),T('cruzes',x=150,y=1000,n=14,esp=120,semente=4,esc=1.3)],cam=cam(1.04,1.0))])
bloco("A vacina existia havia mais de um século. Mas era aplicada com uma lanceta, que arranhava a pele do braço, e quase ninguém queria tomar.",[
  pl([F('liso',cor='#C9B48E'),T('bracoVacina',x=1000,y=560,pele='#C68A62')],cam=cam(1,1.06)),
  pl([F('hospital'),P(x=700,y=1200,h=860,dir=1,vestido='#F4F1EA',chapeu='touca',coque=True,pele='#E1B38A',braco='segurar',item='<rect x="-3" y="40" width="6" height="30" fill="#C9CFD4"/>'),
      P(x=1250,y=1200,h=860,dir=-1,braco='cruzado',fala=True,**PRETA)],cam=cam(1,1.03))])
bloco("Corriam boatos de que ela transmitia outras doenças. Outros diziam que, feita a partir de um vírus de vaca, ela deixaria as pessoas com cara de boi.",[
  pl([cidade(41,casas=False,mata=False,nuvens=False,sol=False),T('fachada',cor='#D9C7B0',y=1180,vaos=[dict(tipo='porta',x=200,w=260,aberta=True),dict(tipo='janela',x=1700,w=240,y=200)]),
      C(n=4,x0=500,x1=1400,y=1180,h=640,semente=42,fala=1,braco='gesto',mulheres=.5,jx=30,yv=20)],cam=cam(1,1.04)),
  pl([F('liso',cor='#EFE3C8'),T('svg',d='<text x="960" y="160" text-anchor="middle" font-family="Fraunces,serif" font-weight="700" font-size="58" fill="#2A2420">A VACINA DA VACA</text>'),
      T('svg',d='<g transform="translate(700 860)"><ellipse cx="0" cy="-140" rx="180" ry="90" fill="#E9E4D8"/><ellipse cx="-60" cy="-160" rx="40" ry="30" fill="#4A3F33"/><ellipse cx="60" cy="-120" rx="50" ry="26" fill="#4A3F33"/><rect x="-150" y="-80" width="24" height="90" fill="#E9E4D8"/><rect x="120" y="-80" width="24" height="90" fill="#E9E4D8"/><rect x="-100" y="-70" width="24" height="80" fill="#D9D4C8"/><rect x="80" y="-70" width="24" height="80" fill="#D9D4C8"/><ellipse cx="220" cy="-190" rx="70" ry="50" fill="#E9E4D8"/><ellipse cx="260" cy="-180" rx="30" ry="22" fill="#D9A3A0"/><path d="M190,-235 l-10,-30 M240,-238 l10,-30" stroke="#C9B48E" stroke-width="10"/><circle cx="215" cy="-200" r="6" fill="#201B1A"/></g>'),
      P(x=1300,y=900,h=480,dir=-1,braco='cabeca',**PRETA),T('tom',cor='#5A4A30',op=.1)],cam=cam(1.02,1.06))])
bloco("Oswaldo Cruz decidiu que não havia mais tempo para convencer ninguém.",[
  pl([F('interior',parede='#E3DCC8',lambri='#7A8F84',piso='#8A6A4A'),T('relogio',x=960,y=200,r=60),T('escrivaninha',x=760,y=900,lampada=True),P(x=600,y=1220,h=860,dir=1,braco='costas',cls='balanco',**OC)],cam=cam(1,1.04,(800,560),(860,560)))])
bloco("No dia trinta e um de outubro de mil novecentos e quatro, foi aprovada a lei que tornava a vacinação obrigatória.",[
  pl([F('tribunal'),C(n=10,x0=200,x1=1800,y=1000,h=260,semente=51,dir=1,elite=1,braco='mix',sentado=False,jx=20)],cam=cam(1,1.04),papel=dict(sup='31 de outubro de 1904',titulo='Lei da vacinação obrigatória'))])
bloco("Poucos dias depois, no dia cinco de novembro, a oposição fundou a Liga Contra a Vacina Obrigatória, presidida pelo senador e militar Lauro Sodré.",[
  pl([F('interior',parede='#C9B79A',lambri='#5A3A26',piso='#4A3020'),T('palanque',x=960,y=900,faixa='LIGA CONTRA A VACINA OBRIGATÓRIA',esc=1.2),
      P(x=1060,y=760,h=380,dir=-1,braco='discursar',fala=True,**LS),C(n=10,x0=100,x1=1800,y=1120,h=420,semente=52,dir=1,elite=.4,braco='mix',jx=30,yv=20)],cam=cam(1,1.04),placa=dict(nome='Lauro Sodré',funcao='Senador e militar',lado='dir'))])
bloco("E então, no dia nove de novembro, um jornal publicou o rascunho das regras da vacinação.",[
  pl([F('interior',parede='#D8CCB2'),T('mesa',x=360,y=760,w=1200,cor='#6B4E34'),T('jornal',x=700,y=300,nome='A NOTÍCIA',manchete='O REGULAMENTO DA VACINA',rot=-2,esc=1.35),SEPIA],cam=cam(1.02,1.12,(960,560),(960,500)),papel=dict(sup='9 de novembro de 1904',titulo='O regulamento vaza'))])
bloco("Sem o comprovante de vacina, ninguém poderia se matricular na escola, conseguir emprego, viajar, casar ou votar.",[
  pl([F('salaAula',texto='MATRÍCULA'),P(x=900,y=1060,h=300,dir=1,crianca=True,camisa='#E4D9C2',pele='#8A5438',calca='#5A5148'),P(x=1300,y=1060,h=480,dir=-1,braco='apontar',paleto='#3F3B38',bigode=True)],p=.8,cam=cam(1,1.03)),
  pl([cidade(25,postes=[400,1500]),T('loja',x=760,y=760,w=420,texto='EMPREGOS'),C(n=7,x0=200,x1=700,y=960,h=160,semente=26,dir=1,braco='mix',jx=10)],p=.7,cam=cam(1,1.03)),
  pl([F('porto',semente=14),T('cais',y=900),T('navio',x=900,y=900,esc=.9),C(n=5,x0=200,x1=700,y=960,h=180,semente=27,dir=1,braco='cruzado',mulheres=.5)],p=.7,cam=cam(1,1.03)),
  pl([F('tribunal'),C(n=6,x0=300,x1=1600,y=1000,h=280,semente=28,dir=1,braco='cruzado',mulheres=.5,elite=.5)],p=.8,cam=cam(1,1.03))])
bloco("Para muita gente, aquilo foi a gota d'água.",[
  pl([cidade(29,ceu='tarde'),C(n=12,x0=0,x1=1900,y=950,h=170,semente=30,braco='mix',fala=.6,mulheres=.4,jx=40),C(n=6,x0=100,x1=1800,y=1060,h=260,semente=32,braco='cartaz',dir=-1,jx=60)],cam=cam(1,1.06))])
# ---------------------------------------------------------------- V
noite_c=dict(ceu='poente',sol=[1500,420,60],corSol='#F2C48A',corNuvem='#D9A98A',morro1='#6A5A4A',morro2='#5A5040',coresMata=['#4A4A36','#545A3E'],chao='#A88A68')
bloco("No dia dez de novembro, estudantes e trabalhadores começaram a se reunir no centro da cidade.",[
  pl([cidade(42,**noite_c,lampioes=[300,1500],acesos=True),C(n=14,x0=-300,x1=1900,y=950,h=160,semente=43,anda=True,dir=1,mulheres=.3,elite=.3),POENTE],cam=cam(1,1.05))],
  cartao=dict(num='V',titulo='Seis dias de guerra'),local=dict(titulo='Centro do Rio',sub='10 de novembro de 1904'))
bloco("No dia seguinte, a Liga marcou um comício no Largo de São Francisco. A polícia proibiu. A multidão foi assim mesmo.",[
  pl([cidade(44,igreja=[1300,.5],escCasas=.8),T('palanque',x=700,y=900,faixa='ABAIXO A VACINA',esc=.8),P(x=760,y=800,h=200,dir=1,braco='discursar',fala=True,**LS),
      C(n=16,x0=100,x1=1800,y=1010,h=200,semente=45,dir=-1,braco='mix',fileiras=2,jx=20),C(n=5,x0=300,x1=1500,y=1060,h=230,semente=46,braco='cartaz',dir=-1)],cam=cam(1,1.04),local=dict(titulo='Largo de São Francisco',sub='11 de novembro'))])
bloco("Quando a polícia avançou, o comício virou batalha.",[
  pl([cidade(47,igreja=[1300,.5],escCasas=.8),C(n=8,x0=-700,x1=300,y=980,h=180,semente=48,anda='correr',dir=1,uniforme=SOL),C(n=10,x0=900,x1=1900,y=1000,h=180,semente=49,anda='correr',dir=1,mulheres=.3),
      T('pedraVoando',x0=1500,y0=860,x1=500,y1=880,alt=200,per=1.4),T('pedraVoando',x0=1700,y0=880,x1=700,y1=880,alt=240,per=1.7,ph=.4),T('poeira',x=600,y=980,n=4,esp=200)],cam=cam(1.02,1.08,(900,600),(1100,600)))])
bloco("Nos dias seguintes, a revolta se espalhou pelo centro e pelos bairros operários.",[
  pl([F('mapa',mar='#1E2C48'),T('svg',d='<g transform="translate(560 140)"><path d="M0,0 L800,0 L800,800 L0,800Z" fill="#C9B48E"/>'+''.join(f'<rect x="{40+(i%8)*95}" y="{40+(i//8)*95}" width="80" height="80" fill="#B8A07E"/>' for i in range(64))+'</g>'),
      T('svg',d=''.join(f'<g transform="translate({600+(i*137)%760} {180+(i*211)%720})"><g data-a="piscar" data-ph="{i}"><circle r="28" fill="#D9602B" opacity=".55"/><circle r="10" fill="#F6D27A"/></g></g>' for i in range(14)))],cam=cam(1,1.08))])
bloco("Os revoltosos viravam bondes, arrancavam trilhos e quebravam os lampiões, tantos que a revolta também ficou conhecida como Quebra-Lampiões.",[
  pl([cidade(50,**noite_c,lampioes=[300,1600],acesos=True),T('bonde',x=820,y=960,esc=.8,rot=-14,cor='#4E5E4A'),T('fogo',x=990,y=900,esc=.9),T('fumaca',x=980,y=760,n=7,esc=1.2),
      C(n=7,x0=100,x1=700,y=990,h=160,semente=51,braco='erguido',cls='pular'),C(n=6,x0=1250,x1=1850,y=1000,h=160,semente=53,braco='arremessar',dir=-1),POENTE],cam=cam(1,1.05)),
  pl([cidade(54,**noite_c),T('trilhos',x=0,y=1000,arrancado=600),C(n=5,x0=300,x1=1500,y=1010,h=200,semente=55,braco='picareta',sujo=.4),POENTE],cam=cam(1,1.04)),
  pl([noiteC(56,lampioes=[]),T('lampiaoQuebrado',x=960,y=1040,inclina=-6,esc=2.4),P(x=1400,y=1060,h=420,dir=-1,braco='arremessar',chapeu='palha',pele='#8A5438'),T('pedraVoando',x0=1350,y0=700,x1=980,y1=480,alt=120,per=1.6),NOITE],cam=cam(1.04,1.1,(960,560),(960,500)),papel=dict(sup='Apelido da revolta',titulo='Quebra-Lampiões'))])
bloco("No bairro da Saúde, perto do porto, as barricadas foram tão fortes que a região ganhou o apelido de Porto Arthur, uma referência a uma batalha que acontecia do outro lado do mundo, na guerra entre a Rússia e o Japão.",[
  pl([cidade(57,**noite_c,escCasas=.9),T('barricada',x=300,y=980,w=600,semente=5),T('barricada',x=1100,y=990,w=600,semente=6),C(n=8,x0=300,x1=1600,y=1000,h=170,semente=58,braco='mix',sujo=.4),POENTE],cam=cam(1,1.05),local=dict(titulo='Bairro da Saúde',sub='"Porto Arthur"')),
  pl([F('mapa'),T('terra',semente=21,cx=640,cy=520,r=360,cor='#C9B48E'),T('terra',semente=22,cx=1420,cy=600,r=220,cor='#B9A6C9'),T('marcador',x=760,y=640,texto='PORTO ARTHUR',lado='esq'),T('marcador',x=1400,y=600,texto='JAPÃO'),T('rota',pontos=[[1400,600],[760,640]])],cam=cam(1,1.05),papel=dict(sup='1904',titulo='Guerra Russo-Japonesa'))])
bloco("Ali, um dos líderes era um homem conhecido como Prata Preta.",[
  pl([noiteC(59,lampioes=[400]),T('barricada',x=200,y=1080,w=900,semente=7,esc=1.4),P(x=1200,y=1200,h=860,dir=-1,braco='erguido',fala=True,**PRETA),POENTE],cam=cam(1,1.04),placa=dict(nome='Prata Preta',funcao='Líder das barricadas da Saúde',lado='esq'))])
bloco("E então, na noite do dia quatorze, a revolta tomou um rumo ainda mais perigoso.",[
  pl([noiteC(60,lampioes=[300,960,1620]),T('fumaca',x=1100,y=700,n=6,esc=1.3,cor='#2A2A2E'),NOITE],cam=cam(1.0,1.1),transicao='mergulho')])
# ---------------------------------------------------------------- VI
bloco("Na Escola Militar da Praia Vermelha, um grupo de oficiais aproveitou o caos para tentar derrubar o presidente.",[
  pl([F('baia',ceu='noite',sol=False,semente=23,paoX=1500),T('lua',x=500,y=160,r=34),T('palacio',x=200,y=880,w=900,cor='#D9D0BC'),T('chao',y=880,cor='#8A7A5E'),NOITE],cam=cam(1,1.04),local=dict(titulo='Praia Vermelha',sub='14 de novembro, noite'))],
  cartao=dict(num='VI',titulo='A noite da Escola Militar'))
bloco("Liderados pelo general Silvestre Travassos, centenas de cadetes saíram armados em direção ao Palácio do Catete.",[
  pl([noiteC(61,lampioes=[400,1400]),P(x=960,y=1200,h=860,dir=1,paleto='#2F3D55',camisa='#2F3D55',calca='#E9E4D8',chapeu='kepi',bigode=True,barba=True,cabelo='#8A8178',pele='#E1B38A',braco='apontar'),NOITE],cam=cam(1,1.03),placa=dict(nome='Silvestre Travassos',funcao='General do Exército',lado='esq')),
  pl([noiteC(62,lampioes=[300,960,1620]),C(n=14,x0=-1200,x1=500,y=980,h=170,semente=63,anda=True,dir=1,uniforme=CAD,fuzil=True,sinc=True,fileiras=2,jx=4,yv=4),NOITE],cam=cam(1,1.04))])
bloco("No caminho, na escuridão da Rua da Passagem, eles deram de cara com as tropas do governo.",[
  pl([noiteC(64,lampioes=[960]),C(n=6,x0=200,x1=700,y=990,h=180,semente=65,dir=1,uniforme=CAD,braco='mirar'),C(n=6,x0=1250,x1=1750,y=990,h=180,semente=66,dir=-1,uniforme=SOL,braco='mirar'),NOITE],cam=cam(1,1.04),local=dict(titulo='Rua da Passagem',sub='Botafogo'))])
bloco("O tiroteio durou pouco. Os cadetes recuaram, o general foi ferido, e a tentativa de golpe terminou antes do amanhecer.",[
  pl([noiteC(67,lampioes=[960]),C(n=6,x0=200,x1=700,y=990,h=180,semente=65,dir=1,uniforme=CAD,braco='mirar'),C(n=6,x0=1250,x1=1750,y=990,h=180,semente=66,dir=-1,uniforme=SOL,braco='mirar'),
      *[T('tiro',x=300+i*90,y=900+(i%2)*6,dir=1,ph=i*.17) for i in range(6)],*[T('tiro',x=1180+i*90,y=900+(i%2)*6,dir=-1,ph=i*.21+.5) for i in range(6)],T('fumaca',x=960,y=880,n=6,cor='#5A5654'),NOITE],cam=cam(1.02,1.08)),
  pl([noiteC(68,lampioes=[]),C(n=8,x0=1500,x1=2200,y=990,h=170,semente=69,anda='correr',dir=-1,uniforme=CAD),T('fumaca',x=900,y=880,n=6,cor='#3A3A3E'),NOITE],cam=cam(1,1.04)),
  pl([F('campo',horizonte=620,ceu='amanhecer' if False else 'tarde',sol=[300,600,60],corSol='#F2C48A'),T('tom',cor='#3A2A20',op=.25),T('fumaca',x=1000,y=700,n=5,cor='#6A6460')],cam=cam(1,1.04))])
bloco("A vacina, que tinha sido o estopim, agora era quase um detalhe.",[
  pl([F('liso',cor='#C9B48E'),T('bracoVacina',x=1000,y=560,pele='#C68A62'),T('tom',cor='#1A1208',op=.3)],cam=cam(1.04,1.0),transicao='mergulho')])
# ---------------------------------------------------------------- VII
bloco("No dia dezesseis de novembro, o governo decretou estado de sítio. No mesmo dia, suspendeu a obrigatoriedade da vacina.",[
  pl([cidade(70,ceu='nublado',sol=False,corNuvem='#D8D8D2'),C(n=6,x0=300,x1=1700,y=950,h=160,semente=71,dir=1,uniforme=SOL,fuzil=True,jx=30)],cam=cam(1,1.04),papel=dict(sup='16 de novembro de 1904',titulo='Estado de sítio')),
  pl([F('interior',parede='#D8CCB2'),T('mesa',x=360,y=760,w=1200,cor='#6B4E34'),T('jornal',x=700,y=300,nome='A NOTÍCIA',manchete='VACINA NÃO É MAIS OBRIGATÓRIA',rot=2,esc=1.35),SEPIA],cam=cam(1.02,1.1))],
  cartao=dict(num='VII',titulo='O fim'))
bloco("Mas a repressão continuou.",[
  pl([noiteC(72,lampioes=[400,1500]),C(n=7,x0=-600,x1=400,y=980,h=170,semente=73,anda=True,dir=1,uniforme=SOL,fuzil=True,sinc=True),NOITE],cam=cam(1,1.04))])
bloco("A polícia passou dias fazendo batidas nos bairros pobres, prendendo não só revoltosos, mas desempregados, ambulantes e qualquer um considerado suspeito.",[
  pl([cidade(40,casas=False,mata=False,sol=False),T('cortico',x=-60,y=780,w=2040,h=420),C(n=4,x0=200,x1=700,y=960,h=300,semente=74,dir=1,uniforme=SOL,fuzil=True),C(n=5,x0=1000,x1=1700,y=950,h=290,semente=75,dir=-1,braco='cabeca',mulheres=.3)],cam=cam(1,1.04)),
  pl([cidade(76,ceu='nublado',sol=False),C(n=8,x0=-300,x1=800,y=960,h=170,semente=77,anda=True,dir=1,sujo=.5,braco='costas'),C(n=4,x0=-400,x1=900,y=1020,h=190,semente=78,anda=True,dir=1,uniforme=SOL,fuzil=True)],cam=cam(1,1.04))])
bloco("O saldo oficial foi de trinta mortos, cento e dez feridos e novecentos e quarenta e cinco presos na Ilha das Cobras.",[
  pl([F('baia',semente=24,ceu='nublado',sol=False,paoX=1700,paoEsc=.8),T('ilhaForte',x=900,y=760,esc=1.1)],cam=cam(1,1.05),local=dict(titulo='Ilha das Cobras',sub='Baía de Guanabara')),
  pl([F('liso',cor='#2A3346'),T('pergaminho',x=560,y=540,sup='SALDO OFICIAL',titulo='30',sub='MORTOS',esc=1.1),T('pergaminho',x=1360,y=540,sup='SALDO OFICIAL',titulo='110',sub='FERIDOS',esc=1.1)],cam=cam(1,1.03)),
  pl([F('liso',cor='#2A3346'),T('pergaminho',x=960,y=540,sup='PRESOS NA ILHA DAS COBRAS',titulo='945',sub='PESSOAS',esc=1.4)],cam=cam(1,1.03))])
bloco("Desses, quatrocentos e sessenta e um foram colocados em navios e mandados para o Acre, a milhares de quilômetros dali, na fronteira da Amazônia.",[
  pl([F('porto',ceu='nublado',sol=False,semente=15),T('navio',x=900,y=1000,esc=1.4),T('cais',y=1000),C(n=6,x0=-100,x1=900,y=1070,h=420,semente=85,dir=1,anda=True,sujo=.6,jx=40,yv=30),
      P(x=1560,y=1100,h=560,dir=-1,paleto='#2F3D55',camisa='#2F3D55',calca='#E9E4D8',chapeu='kepi',pele='#C68A62',bigode=True,fuzil=True)],cam=cam(1,1.04)),
  pl([F('mapa'),T('mapaBrasil',x=300,y=-20,k=30,rota=True,marcadores=[dict(ll=[-43.2,-22.9],texto='RIO DE JANEIRO'),dict(ll=[-68.5,-9.5],texto='ACRE',lado='esq')])],cam=cam(1,1.1,(960,560),(800,500)),papel=dict(sup='Deportados',titulo='461 pessoas')),
  pl([F('floresta',rio=200,horizonte=440,ceu='nublado',sol=False),T('vapor',x=-300,y=760,esc=.6,vel=50)],cam=cam(1,1.04))])
bloco("Prata Preta estava entre eles.",[
  pl([F('porto',ceu='nublado',sol=False,semente=16),T('navio',x=600,y=1060,esc=1.8),P(x=1200,y=1150,h=760,dir=-1,braco='costas',**PRETA)],cam=cam(1.02,1.06),transicao='mergulho')])
# ---------------------------------------------------------------- EPÍLOGO
bloco("Quatro anos depois, em mil novecentos e oito, uma nova epidemia de varíola atingiu o Rio de Janeiro. Desta vez, quase seis mil e quatrocentas pessoas morreram.",[
  pl([cidade(63,ceu='nublado',sol=False),C(n=5,x0=300,x1=1500,y=950,h=150,semente=90,anda=True,dir=-1,mulheres=.4)],cam=cam(1,1.04),local=dict(titulo='Rio de Janeiro',sub='1908')),
  pl([F('liso',cor='#2A3346'),T('pergaminho',x=960,y=540,sup='VARÍOLA · 1908',titulo='~6.400',sub='MORTOS',esc=1.4)],cam=cam(1,1.03))],cartao=dict(num='VIII',titulo='Quatro anos depois'))
bloco("E as filas se formaram sozinhas. Sem lei e sem polícia, a população procurou os postos de vacinação.",[
  pl([cidade(64,casas=False,sol=[320,180,56]),T('casario',y=930,semente=63,x0=-120,x1=1200,h=[180,260]),T('sobrado',x=1240,y=930,w=620,h=300,cor='#F0E5D6'),T('letreiro',x=1550,y=660,w=460,h=54,texto='POSTO DE VACINAÇÃO'),
      C(n=14,x0=60,x1=1180,y=940,h=150,semente=91,dir=1,mulheres=.4,braco='mix',jx=12,yv=8,fileiras=2),P(x=1360,y=935,h=150,dir=-1,vestido='#F4F1EA',chapeu='touca',coque=True,braco='segurar')],cam=cam(1,1.04)),
  pl([F('hospital'),P(x=780,y=1240,h=900,dir=1,vestido='#F4F1EA',chapeu='touca',coque=True,braco='segurar',cls='balanco',pele='#E1B38A'),P(x=1220,y=1240,h=900,dir=-1,braco='segurar',cls='balanco',fase=1.2,**PRETA)],cam=cam(1,1.03))])
bloco("A Revolta da Vacina não foi só sobre uma agulha. Foi sobre uma cidade que mudou rápido demais, e sobre um povo que sentiu que essa mudança estava sendo feita contra ele.",[
  pl([cidade(99,altCasas=[320,400],largCasas=[260,340],cores=['#F0E5D6','#E9DCC4','#E4D6BD','#D9C7B0'],telhados=0,lampioes=[180,560,940,1320,1700],ceu='tarde'),C(n=8,x0=100,x1=1800,y=930,h=130,semente=95,anda=True,elite=.6,mulheres=.5)],cam=cam(1.04,1.0)),
  pl([cidade(70,casas=False,mata=False,horizonte=640,base=980,amp=320,ceu='poente',sol=[1500,420,60],corSol='#F2C48A',corNuvem='#D9A98A'),
      T('svg',d=''.join(f'<g transform="translate({600+i*90} {700-((i*37)%5)*40-i*20})"><rect x="0" y="-60" width="80" height="60" fill="{["#B89463","#A88A6A","#C9A97A","#8A7A62"][i%4]}"/><polygon points="-6,-60 40,-90 86,-60" fill="#7A6A5A"/><rect x="30" y="-36" width="18" height="36" fill="#E7C77A"/></g>' for i in range(9))),POENTE],cam=cam(1.0,1.12,(960,540),(1100,500)))])
json.dump(dict(titulo='A Revolta da Vacina',canal='Curva de Nível',blocos=B),open('blocos-revolta.json','w'),ensure_ascii=False,indent=1)
print(len(B),'blocos',sum(len(b['planos']) for b in B),'planos',sum(len(b['texto']) for b in B),'caracteres')
