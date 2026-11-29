"""Vídeo longo (~27 min): A Revolta da Vacina (Curva de Nível). Gerado por _patch_longa.py a partir de gerar_revolta.py.
Cada BLOCO = um trecho da narração + os planos que o cobrem (peso 'p' divide o tempo do áudio).
O montar.py gera o áudio (ou usa áudios prontos em narracao/), mede as durações e escreve roteiro-revolta.json."""
import json
def F(n,**k):k.update(t='fundo',nome=n);return k
def C(**k):k['t']='multidao';return k
def P(**k):k['t']='pessoa';return k
def T(t,**k):k['t']=t;return k
def cam(z0=1,z1=1.04,c0=(960,540),c1=None):return dict(z=[z0,z1],c=[list(c0),list(c1 or c0)])
def pl(el,p=1,**k):d=dict(el=el,p=p);d.update(k);return d
NOITE=T('tom',cor='#101318',op=.3); POENTE=T('tom',cor='#2A2422',op=.14); SEPIA=T('tom',cor='#3A2A18',op=.12)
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
MAPA=lambda bbox,**k:T('mapaReal',bbox=bbox,**k)
def CH(titulo,sub='',de=.6,ate=None):
    d=dict(titulo=titulo,sub=sub,de=de)
    if ate:d['ate']=ate
    return d
def PG(texto,de=.4):return dict(texto=texto,de=de)
RIO=[-43.2,-22.9]
AV=lambda s=12,**k:F('avenidaCentral',semente=s,**k)
BRB=dict(pele='#EBC4A0',paleto='#2F2A27',camisa='#F0ECE4',calca='#2F2A27',cabelo='#D8D2C8',barba=True,bigode=True)   # Barata Ribeiro
RUI=dict(pele='#EBC4A0',paleto='#2F2A27',camisa='#F0ECE4',calca='#2F2A27',cabelo='#8A8178',careca=True,bigode=True)  # Rui Barbosa
PF=dict(pele='#E1B38A',paleto='#3F3B38',camisa='#F0ECE4',calca='#3A3632',cabelo='#2A1E18',bigode=True)               # Paulo de Frontin
MAR=['#2F3D55','#2F3D55','kepi']
# ---------------------------------------------------------------- ABERTURA
bloco("Em novembro de mil novecentos e quatro, o centro do Rio de Janeiro passou noites inteiras no escuro.",[
  pl([noiteC(33,lampioes=[]),T('lampiaoQuebrado',x=420,y=840,inclina=-10),T('lampiaoQuebrado',x=1180,y=850,inclina=6),T('fumaca',x=1500,y=700,n=6,cor='#2A2A2E',esc=1.2)],cam=cam(1.06,1.0))])
bloco("Os lampiões das ruas tinham sido quebrados, um por um. Bondes estavam tombados no meio das avenidas, alguns ainda em chamas. Os trilhos tinham sido arrancados do chão.",[
  pl([noiteC(34,lampioes=[]),T('lampiaoQuebrado',x=700,y=900,inclina=-14,esc=1.6),C(n=5,x0=200,x1=1700,y=960,h=150,semente=2,braco='arremessar',dir=-1),NOITE],cam=cam(1,1.04,(900,560),(980,560))),
  pl([noiteC(35,lampioes=[]),T('bonde',x=720,y=960,rot=-12,esc=.9,cor='#4E5E4A'),T('fogo',x=900,y=900,esc=.8),T('fumaca',x=880,y=760,n=7,esc=1.3),NOITE],cam=cam(1.3,1.38,(900,760),(900,720)),pergunta=PG('UMA CIDADE INTEIRA <b>NO ESCURO</b>?',.3)),
  pl([noiteC(36,lampioes=[]),T('trilhos',x=0,y=980,arrancado=700),C(n=4,x0=500,x1=1300,y=990,h=170,semente=5,braco='picareta',dir=1,sujo=.4),NOITE],cam=cam(1,1.05,(960,620),(960,600)))])
bloco("Nas esquinas, homens e mulheres empilhavam paralelepípedos, carroças e sacos de areia para fechar as ruas.",[
  pl([noiteC(37,lampioes=[300]),T('barricada',x=620,y=980,w=700,semente=4),C(n=6,x0=500,x1=1400,y=1010,h=180,semente=7,mulheres=.4,braco='mix',sujo=.3),
      P(x=1500,y=1000,h=190,dir=-1,anda=True,saco=True,braco='ombro',**PRETA),NOITE],cam=cam(1.02,1.06))])
bloco("Do outro lado, a polícia, a cavalaria e o Exército.",[
  pl([noiteC(38,lampioes=[400,1500]),C(n=9,x0=1900,x1=900,y=980,h=170,semente=9,anda=True,dir=-1,uniforme=SOL,fuzil=True,sinc=True,jx=6,yv=4),
      T('cavalo',x=600,y=1000,esc=.5,anda=True,vel=-60,cavaleiro=dict(paleto='#2F3D55',camisa='#2F3D55',calca='#E9E4D8',chapeu='kepi',bigode=True,pele='#C68A62')),NOITE],cam=cam(1,1.04,(1000,560),(900,560)))])
bloco("Durante seis dias, a capital do Brasil viveu uma guerra urbana.",[
  pl([noiteC(42,lampioes=[300,1600],acesos=True),C(n=8,x0=100,x1=900,y=990,h=170,semente=43,braco='arremessar',dir=1,sujo=.3),C(n=6,x0=1300,x1=1850,y=990,h=170,semente=44,dir=-1,uniforme=SOL,braco='mirar'),T('fumaca',x=1000,y=800,n=5,cor='#3A3A3E'),NOITE],cam=cam(1,1.06))])
bloco("O motivo, pelo menos o motivo que estava escrito nos jornais, era uma vacina.",[
  pl([F('interior',parede='#D8CCB2'),T('mesa',x=360,y=760,w=1200,cor='#6B4E34'),T('jornal',x=700,y=330,nome='A NOTÍCIA',manchete='A VACINA OBRIGATÓRIA',rot=-3,esc=1.3),SEPIA],cam=cam(1.05,1.12,(960,560),(960,520)),pergunta=PG('UMA GUERRA POR CAUSA DE <b>UMA VACINA</b>?',1.0))])
bloco("Uma revolta que juntou estivadores, operários, estudantes, monarquistas e até generais. Que terminou com tiros a poucos quilômetros do palácio presidencial, e com centenas de pessoas embarcadas à força num navio rumo ao coração da Amazônia.",[
  pl([F('porto',semente=31,sol=[1500,220,50]),T('cais',y=900),T('navio',x=1100,y=900,esc=.9),C(n=7,x0=100,x1=1000,y=960,h=180,semente=32,anda=True,dir=1,sacos=.7,sujo=.4)],cam=cam(1,1.04,(900,560),(1000,560))),
  pl([noiteC(40,lampioes=[500,1400],acesos=True),T('palacioCatete',x=420,y=780,esc=.95),C(n=9,x0=300,x1=1700,y=990,h=170,semente=41,dir=-1,uniforme=SOL,fuzil=True,sinc=True,jx=6),NOITE],cam=cam(1,1.05)),
  pl([MAPA([-80,-35,-30,8],destaques={'BRA':'#D9A441'},estados={'AC':'#C9573A','RJ':'#C9573A'},rios=5,rotulos=['BRA'],
      rotas=[dict(pts=[RIO,[-39,-14],[-35,-6],[-44,-1.5],[-50,-.5],[-56,-3],[-60,-3.2],[-64,-6],[-67.8,-9.9]],de=.5,ate=4)],
      marcadores=[dict(ll=RIO,texto='RIO DE JANEIRO'),dict(ll=[-67.8,-9.9],texto='ACRE',lado='esq')])],cam=cam(1,1.06,(960,560),(900,520)),pergunta=PG('COMO <b>461 PESSOAS</b> FORAM PARAR NO ACRE?',.6))])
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
bloco("A cidade tinha quase oitocentos mil habitantes e não parava de crescer. Chegava gente do interior, ex-escravizados libertos pela abolição, imigrantes portugueses, italianos e espanhóis. E todo mundo disputava espaço num centro antigo, espremido entre o mar e os morros.",[
  pl([cidade(26,horizonte=520,base=760,escCasas=.6,sol=[1500,190,52]),C(n=12,x0=-100,x1=1900,y=860,h=110,semente=27,anda=True,dir=1,mulheres=.4,sacos=.3),C(n=10,x0=0,x1=1900,y=930,h=130,semente=28,anda=True,dir=-1,mulheres=.4,criancas=.2)],cam=cam(1,1.04)),
  pl([F('porto',semente=29,sol=[400,200,50]),T('cais',y=900),T('navio',x=700,y=900,esc=1),C(n=8,x0=900,x1=1900,y=960,h=200,semente=30,anda=True,dir=1,mochilas=.6,sacos=.5,mulheres=.4,criancas=.3)],cam=cam(1.02,1.06,(1100,580),(1200,580)))])
bloco("O centro era um emaranhado de ruas estreitas, sobrados antigos e cortiços, onde famílias inteiras dividiam um único cômodo, sem água encanada e sem esgoto.",[
  pl([cidade(40,casas=False,mata=False,sol=[300,180,50]),T('cortico',x=-60,y=780,w=2040,h=420),C(n=8,x0=120,x1=1800,y=930,h=300,semente=8,braco='mix',mulheres=.5,jx=60,yv=40,sujo=.4,criancas=.2)],cam=cam(1.02,1.06)),
  pl([F('interior',parede='#C9B79A',lambri='#6B4E34',piso='#5C4030'),T('rede',x=200,y=700),T('cama',x=1300,y=900),T('fogueira',x=900,y=960,panela=True,esc=.6),
      P(x=700,y=1060,h=420,dir=1,vestido='#7A5E54',coque=True,pele='#8A5438',braco='segurar'),P(x=1100,y=1060,h=260,dir=-1,crianca=True,camisa='#E4D9C2',pele='#8A5438',calca='#5A5148'),P(x=1500,y=1060,h=440,dir=-1,sentado=True,**PRETA)],cam=cam(1,1.03))])
bloco("Navios estrangeiros evitavam o porto. Muitos preferiam seguir viagem direto para Buenos Aires.",[
  pl([F('baia',semente=22,sol=[1500,200,50],paoX=1600),T('navio',x=300,y=780,esc=.6,mv=[700,0]),T('fumaca',x=480,y=690,n=5,cor='#5A5654',esc=.7)],cam=cam(1,1.04,(900,540),(1060,540))),
  pl([MAPA([-72,-42,-30,-8],destaques={'BRA':'#D9A441','ARG':'#9AA3B2'},rotulos=['BRA','ARG','URY'],rios=4,rotas=[dict(pts=[RIO,[-44.5,-25.5],[-47.5,-29],[-50.5,-33],[-54,-35.6],[-58.4,-34.6]],de=.4,ate=3.5)],
      marcadores=[dict(ll=RIO,texto='RIO DE JANEIRO'),dict(ll=[-58.4,-34.6],texto='BUENOS AIRES',lado='esq')]),
      ],cam=cam(1,1.06,(900,560),(900,640)))])
bloco("Entre marinheiros e viajantes, o Rio ganhou um apelido sinistro: túmulo dos estrangeiros. Quem chegava da Europa não tinha nenhuma defesa contra a febre amarela, e podia morrer em poucos dias.",[
  pl([F('porto',semente=33,ceu='nublado',sol=False),T('cais',y=920),T('navio',x=1000,y=920,esc=1.1),P(x=500,y=1000,h=330,dir=1,anda=True,vel=40,paleto='#3F4A5A',camisa='#F0ECE4',calca='#3A3632',chapeu='palha',bigode=True,pele='#F1CFB0',mochila=True)],cam=cam(1,1.04),chamada=CH('O TÚMULO DOS|<b>ESTRANGEIROS</b>','Apelido do porto do Rio')),
  pl([F('campo',horizonte=600,ceu='nublado',sol=False,chao='#8A9A66'),T('cruzes',x=300,y=900,n=12,esp=110,semente=8),P(x=1500,y=1000,h=320,dir=-1,vestido='#2F2A27',coque=True,pele='#F1CFB0',braco='cruzado')],cam=cam(1.04,1.0))])
bloco("E isso era um problema enorme para um país que vivia de vender café. Era pelo porto do Rio que boa parte da riqueza brasileira saía para o mundo, e era por ele que chegavam os imigrantes que as fazendas tanto queriam.",[
  pl([F('porto',semente=34,sol=[1500,200,52]),T('cais',y=900),T('navio',x=1200,y=900,esc=.95),T('saco',x=300,y=900,esc=1.2),T('saco',x=380,y=900,esc=1.2),T('saco',x=340,y=860,esc=1.2),
      C(n=6,x0=500,x1=1100,y=960,h=190,semente=35,anda=True,dir=1,sacos=1,sujo=.3,braco='ombro')],cam=cam(1,1.04,(860,560),(960,560))),
  pl([F('plantacao',sol=[400,200,50]),C(n=7,x0=200,x1=1700,y=900,h=170,semente=36,braco='picar',chapeu='palha',sujo=.3,jx=40,yv=30)],cam=cam(1,1.04))])
bloco("O motivo eram as doenças.",[
  pl([F('hospital'),T('pacienteCama',x=160,y=900,marcas=True),T('pacienteCama',x=760,y=900,pele='#8A5438',cor='#C9B79A'),T('pacienteCama',x=1360,y=900,marcas=True,pele='#E1B38A')],cam=cam(1,1.04))])
bloco("A febre amarela matava todos os verões. A peste bubônica chegava com os ratos dos navios. E a varíola voltava em ondas, deixando cicatrizes em quem sobrevivia.",[
  pl([F('grade0',cor='#2A3346') if False else F('liso',cor='#2A3346'),T('grade',x=230,y=330,cols=21,rows=7,gx=70,gy=88,destaques=list(range(0,147,4)))],cam=cam(1,1.02),papel=dict(sup='Rio de Janeiro',titulo='Febre amarela · Peste · Varíola')),
  pl([F('porto',semente=12,ceu='nublado',sol=False),T('cais',y=900),T('navio',x=900,y=900,esc=1.1),T('rato',x=900,y=900,mv=[-700,60]),T('rato',x=1000,y=905,mv=[-900,80]),T('rato',x=1100,y=902,mv=[-800,70])],cam=cam(1.05,1.1,(800,700),(700,720))),
  pl([F('hospital'),T('pacienteCama',x=400,y=1000,marcas=True,esc=1.6,pele='#C68A62'),P(x=1400,y=1200,h=820,dir=-1,vestido='#F4F1EA',chapeu='touca',coque=True,pele='#E1B38A',braco='segurar')],cam=cam(1.04,1.1,(900,560),(860,560)))])
bloco("A febre amarela começava como uma gripe forte. Em muitos casos, parecia passar. Mas, em alguns, voltava pior: a pele ficava amarelada, vinham as hemorragias e um vômito escuro, que o povo chamava de vômito negro.",[
  pl([F('interior',parede='#C9B79A',lambri='#6B4E34',piso='#5C4030'),T('cama',x=700,y=900),P(x=1300,y=1100,h=560,dir=-1,vestido='#7A5E54',coque=True,pele='#E1B38A',braco='segurar',cls='balanco')],cam=cam(1,1.05)),
  pl([F('hospital'),T('pacienteCama',x=500,y=1000,esc=1.8,pele='#D9B86A'),T('tom',cor='#3A3A20',op=.12)],cam=cam(1.06,1.14,(900,620),(860,600)))])
bloco("Em mil novecentos e dois, quase mil pessoas morreram só de febre amarela na capital. E os médicos nem concordavam sobre a causa. Muitos ainda acreditavam nos miasmas, um ar podre que subiria do lixo, dos pântanos e dos esgotos a céu aberto.",[
  pl([F('liso',cor='#2A3346'),T('grade',x=230,y=330,cols=21,rows=7,gx=70,gy=88,destaques=list(range(0,147,3)))],cam=cam(1,1.02),chamada=CH('FEBRE|<b>AMARELA</b>','Quase mil mortos em 1902')),
  pl([cidade(37,ceu='nublado',sol=False,corNuvem='#D8D8D2'),T('nevoaChao',y=980,n=6),C(n=6,x0=200,x1=1700,y=960,h=160,semente=38,anda=True,dir=-1,braco='cabeca',mulheres=.4),T('tom',cor='#3A4030',op=.12)],cam=cam(1,1.05))])
bloco("As autoridades já tinham tentado resolver o problema na marra. Em mil oitocentos e noventa e três, o prefeito Barata Ribeiro mandou demolir o maior cortiço da cidade, o Cabeça de Porco, onde viviam centenas de pessoas. Guarde esse nome, Barata Ribeiro, porque ele vai voltar nessa história.",[
  pl([cidade(39,casas=False,mata=False,sol=[300,180,50]),T('cortico',x=-60,y=780,w=2040,h=420),T('letreiro',x=760,y=380,w=400,h=60,texto='CABEÇA DE PORCO'),C(n=6,x0=200,x1=1800,y=930,h=280,semente=39,braco='mix',mulheres=.5,criancas=.3,sujo=.3)],cam=cam(1,1.04),chamada=CH('CABEÇA|DE <b>PORCO</b>','Demolido em 1893')),
  pl([noiteC(40,lampioes=[400,1500],acesos=True),T('parede',x=820,y=780,w=420,h=230,cor='#E4D6BD'),T('parede',x=1340,y=780,w=320,h=190,cor='#BE9D92'),T('entulho',x=780,y=820,w=520),T('entulho',x=1300,y=830,w=420,cor='#B5A083'),T('poeira',x=900,y=780,n=6,esp=170),C(n=4,x0=900,x1=1700,y=880,h=130,semente=41,braco='picareta',dir=-1,sujo=.6,chapeu='palha'),NOITE],cam=cam(1,1.04)),
  pl([F('interior',parede='#D9C9A8',lambri='#5A3A26',piso='#4A3020'),T('retrato',x=1250,y=200),P(x=900,y=1220,h=860,dir=1,braco='costas',cls='balanco',**BRB)],cam=cam(1,1.03),placa=dict(nome='Barata Ribeiro',funcao='Prefeito do Rio (1892–1893)',lado='dir'))])
bloco("Em mil novecentos e dois, um novo presidente tomou posse com uma promessa: sanear e modernizar a capital. O nome dele era Rodrigues Alves.",[
  pl([cidade(60,horizonte=520,base=700,casas=False,sol=[1500,200,54]),T('palacio',x=520,y=760,w=900),T('mastro',x=470,y=760),C(n=8,x0=200,x1=1700,y=900,h=120,semente=13,dir=1,elite=.6,mulheres=.3)],cam=cam(1,1.04)),
  pl([F('interior',parede='#D9C9A8',lambri='#5A3A26',piso='#4A3020'),T('quadro',x=1300,y=180),T('bandeira',x=300,y=300,esc=1.3),
      P(x=980,y=1220,h=860,dir=-1,braco='costas',cls='balanco',**RA)],cam=cam(1,1.03),placa=dict(nome='Rodrigues Alves',funcao='Presidente da República (1902–1906)',lado='esq'))])
# ---------------------------------------------------------------- II
ruinas=[T('parede',x=820,y=780,w=420,h=230,cor='#E4D6BD'),T('parede',x=1340,y=780,w=320,h=190,cor='#BE9D92'),T('parede',x=1700,y=780,w=320,h=250,cor='#BAA6BB'),
  T('entulho',x=780,y=820,w=520),T('entulho',x=1300,y=830,w=420,cor='#B5A083'),T('entulho',x=1680,y=820,w=420),T('poeira',x=900,y=780,n=6,esp=170)]
def ops(xs,y,h,s0=0):return [P(x=x,y=y,h=h,dir=-1,pele=['#8A5438','#C68A62','#6E4029','#A76F4B'][(i+s0)%4],camisa=['#E4D9C2','#C7D1D9','#F0ECE4','#D8CBB0'][(i+s0)%4],calca='#5A5148',chapeu='palha',braco='picareta',fase=i*1.7,suspensorio=i%2==0,sujo=.6) for i,x in enumerate(xs)]
bloco("O plano tinha três frentes. O governo federal reconstruiria o porto e abriria uma grande avenida no centro. A prefeitura redesenharia as ruas da cidade. E a saúde pública declararia guerra às epidemias.",[
  pl([F('liso',cor='#2A3346'),T('svg',d=''.join(f'<g transform="translate({420+i*540} 560)"><rect x="-200" y="-170" width="400" height="340" fill="#1E2C48" stroke="#D9A441" stroke-width="5"/><text y="-40" text-anchor="middle" font-family="Fraunces,serif" font-weight="700" font-size="120" fill="#D9A441">{n}</text><text y="90" text-anchor="middle" font-family="Barlow Condensed,sans-serif" font-weight="800" font-size="56" fill="#F4F1EA">{t}</text></g>' for i,(n,t) in enumerate([('1','O PORTO'),('2','AS RUAS'),('3','A SAÚDE')])))],cam=cam(1,1.04),chamada=CH('TRÊS|<b>FRENTES</b>','O plano de Rodrigues Alves')),
  pl([F('porto',semente=42,sol=[1500,200,52]),T('cais',y=900),T('guindaste',x=600,y=900) if False else T('navio',x=1300,y=900,esc=.8),C(n=8,x0=100,x1=1100,y=960,h=180,semente=43,braco='picareta',sujo=.5,chapeu='palha',jx=30)],cam=cam(1,1.04))])
bloco("E Rodrigues Alves tinha pressa. O mandato durava quatro anos, e ele queria ver tudo pronto antes de sair.",[
  pl([F('interior',parede='#D9C9A8',lambri='#5A3A26',piso='#4A3020'),T('relogio',x=960,y=200,r=70),T('mesa',x=500,y=820,w=900,cor='#6B4E34'),P(x=1400,y=1220,h=860,dir=-1,braco='costas',cls='balanco',**RA)],cam=cam(1,1.06,(960,500),(1100,560)))])
bloco("Para a reforma da cidade, Rodrigues Alves escolheu o engenheiro Pereira Passos como prefeito.",[
  pl([cidade(52,casas=False,sol=[1600,200,52]),T('casario',y=780,semente=53,x0=-120,x1=600)]+ruinas[:4]+[P(x=760,y=1020,h=580,dir=1,braco='segurar',item='<rect x="-6" y="40" width="44" height="34" fill="#EFE3C8" transform="rotate(-10)"/>',**PP)],
     cam=cam(1,1.03),placa=dict(nome='Pereira Passos',funcao='Prefeito do Rio de Janeiro',lado='dir'))],cartao=dict(num='II',titulo='O bota-abaixo'))
bloco("Passos tinha um plano inspirado em Paris: abrir avenidas largas, alargar ruas e derrubar tudo o que estivesse no caminho.",[
  pl([F('interior',parede='#DCCFB4'),T('mesa',x=360,y=700,w=1200,cor='#6B4E34'),T('svg',d='<g transform="translate(560 520) rotate(-2)"><rect width="800" height="180" fill="#EFE3C8"/>'+''.join(f'<rect x="{30+i*70}" y="{20+(i%3)*30}" width="{50+(i%2)*20}" height="{40+(i%3)*20}" fill="#C9B48E"/>' for i in range(11))+'<rect x="0" y="80" width="800" height="26" fill="#B33A3A" opacity=".8"/><rect x="380" y="0" width="22" height="180" fill="#B33A3A" opacity=".8"/></g>'),
      P(x=420,y=1200,h=820,dir=1,braco='apontar',**PP)],cam=cam(1,1.04,(960,560),(1000,600))),
  pl([cidade(99,altCasas=[300,380],largCasas=[260,340],cores=['#F0E5D6','#E9DCC4','#E4D6BD','#D9C7B0'],telhados=0,lampioes=[180,560,940,1320,1700]),C(n=6,x0=200,x1=1700,y=930,h=130,semente=3,anda=True,dir=1,elite=.7,mulheres=.4)],cam=cam(1.05,1.0),local=dict(titulo='Paris',sub='Modelo da reforma'))])
bloco("Ele conhecia Paris de perto. Tinha morado lá na juventude, justamente na época em que o barão Haussmann rasgava a cidade velha para abrir os grandes bulevares.",[
  pl([MAPA([-50,-30,15,55],estilo='papel',destaques={'FRA':'#C9573A','BRA':'#D9A441'},rios=False,rotulos=['FRA','BRA'],rotas=[dict(pts=[RIO,[-30,-5],[-20,20],[-10,40],[2.35,48.85]],cor='#2B2420',tracejado=True,de=.4,ate=3)],
      marcadores=[dict(ll=[2.35,48.85],texto='PARIS'),dict(ll=RIO,texto='RIO',lado='esq')])],cam=cam(1,1.05)),
  pl([AV(55,ceu='tarde',sol=[1500,300,56]),C(n=8,x0=100,x1=1800,y=960,h=150,semente=56,anda=True,elite=.9,mulheres=.5),T('tilburi',x=-200,y=1010,vel=90,passageiro={})],cam=cam(1.04,1.0),local=dict(titulo='Paris',sub='Os bulevares de Haussmann'))])
bloco("E foi exatamente o que aconteceu.",[
  pl([cidade(52,x1=700,casas=False,sol=[1600,200,52]),T('casario',y=780,semente=52,x0=-120,x1=760)]+ruinas+ops([980,1250,1520,1800],880,130),cam=cam(1,1.04))])
bloco("Em poucos anos, centenas de prédios vieram abaixo. Os cortiços foram demolidos, e quem morava neles teve que sair.",[
  pl([cidade(4,casas=False,sol=[1500,180,50]),T('parede',x=-200,y=860,w=900,h=420,cor='#E4D6BD'),T('parede',x=1150,y=860,w=900,h=330,cor='#BE9D92'),T('entulho',x=-100,y=900,w=900),T('entulho',x=1200,y=900,w=800,cor='#B5A083'),T('poeira',x=300,y=820,n=6,esp=230)]+ops([560,1020,1460],1080,520),cam=cam(1,1.04)),
  pl([cidade(61,ceu='tarde',postes=[300,1100,1800]),T('carroca',x=1500,y=950,mv=[-700,0],carga=True,esc=.9),C(n=9,x0=300,x1=1900,y=940,h=150,semente=63,anda=True,dir=-1,mulheres=.5,braco='mix',sujo=.3,criancas=.2),C(n=5,x0=500,x1=1800,y=1010,h=175,semente=64,anda=True,dir=-1,mulheres=.5,sacos=.4)],cam=cam(1.02,1.06,(1060,560),(860,560)))])
bloco('A população chamou a reforma de "bota-abaixo".',[
  pl([F('interior',parede='#D8CCB2'),T('mesa',x=360,y=760,w=1200,cor='#6B4E34'),T('jornal',x=760,y=300,nome='GAZETA',manchete='O BOTA-ABAIXO',rot=3,esc=1.3),SEPIA],cam=cam(1.04,1.12,(960,560),(980,520)))])
bloco("E não eram só os prédios. Passos baixou uma série de decretos para mudar os costumes da cidade. Ficou proibido vender leite levando a vaca de porta em porta, criar porcos no centro, deixar cachorros soltos, cuspir no chão dos bondes. Quiosques populares foram fechados, e os ambulantes passaram a ser perseguidos. Nos jornais, um bordão virou moda: o Rio civiliza-se.",[
  pl([cidade(65,postes=[400,1500]),T('quiosque',x=700,y=900),C(n=4,x0=500,x1=900,y=960,h=170,semente=66,braco='mix',sujo=.3),C(n=4,x0=-500,x1=200,y=970,h=170,semente=67,anda=True,dir=1,uniforme=SOL)],cam=cam(1,1.04),chamada=CH('O RIO|<b>CIVILIZA-SE</b>','Os decretos de Pereira Passos')),
  pl([cidade(68,altCasas=[240,300]),T('cavalo',x=1400,y=980,esc=.6,cor='#E9E4D8',anda=True,vel=-50),P(x=1650,y=990,h=200,dir=-1,anda=True,vel=-50,**PRETA),C(n=3,x0=300,x1=700,y=990,h=200,semente=69,braco='apontar',uniforme=SOL)],cam=cam(1,1.04)),
  pl([F('interior',parede='#D8CCB2'),T('mesa',x=360,y=760,w=1200,cor='#6B4E34'),T('jornal',x=760,y=300,nome='GAZETA DE NOTÍCIAS',manchete='O RIO CIVILIZA-SE',rot=-2,esc=1.3),SEPIA],cam=cam(1.04,1.1))])
bloco("Sem ter para onde ir, muitas famílias pobres subiram os morros ao redor do centro, ou foram para os subúrbios, cada vez mais longe do trabalho.",[
  pl([cidade(70,casas=False,mata=False,horizonte=640,base=980,amp=320,morro1='#7D8967',morro2='#6E875A',sol=[300,170,50]),
      T('svg',d=''.join(f'<g transform="translate({600+i*90} {700-((i*37)%5)*40-i*20})"><rect x="0" y="-60" width="80" height="60" fill="{["#B89463","#A88A6A","#C9A97A","#8A7A62"][i%4]}"/><polygon points="-6,-60 40,-90 86,-60" fill="#7A6A5A"/><rect x="30" y="-36" width="18" height="36" fill="#4A3326"/></g>' for i in range(9))),
      C(n=6,x0=100,x1=700,y=1010,h=150,semente=71,anda=True,dir=1,mulheres=.5,sacos=.5,criancas=.2)],cam=cam(1,1.05,(900,620),(1000,560)))])
bloco("Ao mesmo tempo, os aluguéis no centro dispararam. Quem ficou passou a pagar mais para morar pior. E o morro da Providência, ao lado do porto, onde poucos anos antes tinham se instalado soldados que voltavam da Guerra de Canudos, foi se enchendo de barracos. O povo chamava aquele lugar de Morro da Favella.",[
  pl([F('interior',parede='#B8A88A',lambri='#5A3F2A',piso='#4A3020'),T('rede',x=300,y=700),P(x=700,y=1200,h=820,dir=1,paleto='#3F3B38',calca='#3A3632',bigode=True,braco='segurar',fala=True,item='<rect x="-6" y="40" width="44" height="34" fill="#EFE3C8"/>'),P(x=1250,y=1200,h=820,dir=-1,braco='cruzado',**PRETA)],cam=cam(1,1.03)),
  pl([cidade(71,casas=False,mata=False,horizonte=640,base=980,amp=320,sol=[1500,170,50]),
      T('svg',d=''.join(f'<g transform="translate({500+i*85} {720-((i*37)%5)*36-i*24})"><rect x="0" y="-56" width="76" height="56" fill="{["#B89463","#A88A6A","#C9A97A","#8A7A62"][i%4]}"/><polygon points="-6,-56 38,-84 82,-56" fill="#7A6A5A"/><rect x="28" y="-34" width="16" height="34" fill="#4A3326"/></g>' for i in range(12))),
      T('passaros',x=900,y=220,n=4),C(n=5,x0=200,x1=900,y=1010,h=160,semente=72,anda=True,dir=1,sacos=.5,mulheres=.5)],cam=cam(1.04,1.12,(1000,600),(1100,520)),local=dict(titulo='Morro da Favella',sub='Hoje, Morro da Providência'))])
bloco("No lugar das casas antigas surgiu a Avenida Central, com prédios elegantes, calçadas largas e iluminação moderna.",[
  pl([cidade(99,altCasas=[320,400],largCasas=[260,340],cores=['#F0E5D6','#E9DCC4','#E4D6BD','#D9C7B0'],telhados=0,lampioes=[180,560,940,1320,1700],sol=[1500,180,54]),
      T('arvore',x=380,y=900,r=50),T('arvore',x=1140,y=900,r=50),C(n=8,x0=100,x1=1800,y=930,h=130,semente=17,anda=True,elite=.8,mulheres=.5),T('carroca',x=-200,y=960,mv=[800,0],esc=.7)],cam=cam(1.04,1.0),local=dict(titulo='Avenida Central',sub='Hoje, Avenida Rio Branco'))])
bloco("As obras ficaram nas mãos de uma comissão chefiada pelo engenheiro Paulo de Frontin. Tudo foi acelerado ao máximo, e a avenida foi inaugurada no dia sete de setembro de mil novecentos e quatro, com muitas fachadas ainda por construir.",[
  pl([F('interior',parede='#DCCFB4'),T('mesa',x=360,y=760,w=1200,cor='#6B4E34'),T('cavalete',x=1350,y=900),P(x=700,y=1220,h=860,dir=1,braco='apontar',**PF)],cam=cam(1,1.03),placa=dict(nome='Paulo de Frontin',funcao='Engenheiro da Avenida Central',lado='dir')),
  pl([AV(58,obras=[300,1300]),T('frente',tipo='poste',lado='dir'),C(n=6,x0=200,x1=1700,y=1000,h=170,semente=59,braco='picareta',sujo=.5,chapeu='palha',jx=50)],cam=cam(1,1.04,(900,560),(1100,560)),chamada=CH('AVENIDA|<b>CENTRAL</b>','Inaugurada em 7/9/1904')),
  pl([AV(60,ceu='tarde',sol=[300,300,56]),T('bondeBurro',x=-400,y=980,vel=70),T('tilburi',x=2100,y=1010,vel=-90,passageiro={}),C(n=9,x0=100,x1=1800,y=1040,h=180,semente=61,anda=True,elite=.8,mulheres=.5),T('frente',tipo='multidao',lado='ambos',cor='#2A2622')],cam=cam(1.02,1.02,(700,560),(1200,560)))])
bloco("Para a elite, aquilo era motivo de orgulho. Ela queria uma capital que parecesse europeia, com cafés, confeitarias, teatros e vitrines. Na ponta da nova avenida, começaria a ser erguido o Theatro Municipal.",[
  pl([AV(62,sol=[1500,200,54]),C(n=10,x0=100,x1=1800,y=1000,h=180,semente=63,anda=True,elite=1,mulheres=.6),T('tilburi',x=-300,y=1040,vel=100,passageiro=dict(vestido='#7A5E54',coque=True,chapeu='feminino',pele='#F1CFB0'))],cam=cam(1,1.04)),
  pl([F('interior',parede='#E9DCC4',lambri='#7A5A3C',piso='#6B4E34'),T('mesaBar',x=600,y=1000,copos=True,esc=1.6),T('mesaBar',x=1300,y=1000,copos=True,esc=1.6),C(n=4,x0=300,x1=1600,y=1060,h=420,semente=64,elite=1,mulheres=.5,fala=.6,braco='mix',jx=40)],cam=cam(1,1.03)),
  pl([cidade(65,casas=False,sol=[400,200,52]),T('igrejaBarroca',x=960,y=800,esc=1,cor='#EDE4D3',cupula='#7A8A6A'),C(n=6,x0=300,x1=1600,y=930,h=140,semente=66,braco='picareta',sujo=.4,chapeu='palha')],cam=cam(1,1.05),local=dict(titulo='Theatro Municipal',sub='Obras a partir de 1905'))])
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
bloco("Paulista de São Luiz do Paraitinga, ele tinha voltado da França para dirigir um pequeno laboratório na antiga fazenda de Manguinhos, nos arredores do Rio, criado para fabricar soro contra a peste bubônica.",[
  pl([MAPA([-60,-30,15,55],estilo='escuro',destaques={'FRA':'#D9A441','BRA':'#D9A441'},rios=False,rotulos=['FRA','BRA'],rotas=[dict(pts=[[2.35,48.85],[-10,40],[-20,20],[-30,-5],RIO],tracejado=True,de=.4,ate=3)],
      marcadores=[dict(ll=[2.35,48.85],texto='INSTITUTO PASTEUR'),dict(ll=RIO,texto='MANGUINHOS',lado='esq')])],cam=cam(1,1.05)),
  pl([F('campo',horizonte=600,sol=[1500,200,52],chao='#7E9A58'),T('galpao',x=700,y=860,esc=1.1),T('arvore',x=400,y=860,r=60),T('arvore',x=1500,y=860,r=56),P(x=1250,y=900,h=200,dir=-1,anda=True,vel=-35,**OC)],cam=cam(1,1.04),local=dict(titulo='Manguinhos',sub='Instituto Soroterápico'))])
bloco("Em março de mil novecentos e três, ele assumiu a Diretoria-Geral de Saúde Pública e declarou guerra às epidemias.",[
  pl([cidade(17,postes=[500,1500]),T('loja',x=760,y=760,w=420,texto='SAÚDE PÚBLICA',toldo='#3F6A4A'),C(n=7,x0=-400,x1=500,y=960,h=160,semente=71,anda=True,dir=1,uniforme=SAN,sinc=True)],cam=cam(1,1.04),papel=dict(sup='Março de 1903',titulo='Guerra às epidemias'))])
bloco("A primeira batalha seria contra a febre amarela. E aqui Oswaldo Cruz apostou numa ideia que muitos colegas achavam absurda: a de que a doença não vinha do ar podre, mas de um mosquito. A teoria tinha sido defendida pelo médico cubano Carlos Finlay e confirmada poucos anos antes em Havana, onde a eliminação dos criadouros praticamente acabou com a febre.",[
  pl([F('liso',cor='#C9B48E'),T('lupa',x=960,y=540,esc=2.2),T('svg',d='<g transform="translate(940 520) scale(3)"><ellipse cx="0" cy="0" rx="22" ry="6" fill="#2B2420"/><circle cx="-24" cy="-2" r="6" fill="#2B2420"/><path d="M-4,-4 L-30,-34 M4,-4 L20,-36 M-10,4 L-30,24 M0,5 L-6,30 M10,4 L26,26" stroke="#2B2420" stroke-width="1.6"/><path d="M-6,-6 Q-30,-40 -2,-30Z M6,-6 Q30,-40 2,-30Z" fill="#E9F0F2" opacity=".7"/></g>')],cam=cam(1,1.08),chamada=CH('A TEORIA DO|<b>MOSQUITO</b>','Carlos Finlay, Cuba')),
  pl([MAPA([-95,5,-55,32],destaques={'CUB':'#D9A441'},rios=False,rotulos=['CUB','MEX'],marcadores=[dict(ll=[-82.36,23.13],texto='HAVANA')])],cam=cam(1,1.06,(960,540),(860,520)))])
bloco("Contra a febre amarela, criou as brigadas mata-mosquitos: agentes uniformizados que entravam nas casas, inspecionavam quintais, esvaziavam caixas d'água e, quando achavam necessário, interditavam imóveis.",[
  pl([cidade(18,postes=[400,1300]),C(n=6,x0=-500,x1=400,y=960,h=160,semente=72,anda=True,dir=1,uniforme=SAN,sinc=True),C(n=6,x0=900,x1=1850,y=930,h=140,semente=73,braco='mix',dir=-1,mulheres=.4)],cam=cam(1,1.04,(900,560),(1020,560))),
  pl([T('fachada',cor='#E4D6BD',y=1180,vaos=[dict(tipo='porta',x=1180,w=300,aberta=True),dict(tipo='janela',x=260,w=240,y=180),dict(tipo='janela',x=1760,w=240,y=180)]),
      P(x=640,y=1180,h=640,dir=1,paleto='#E9E4D8',camisa='#E9E4D8',calca='#E9E4D8',chapeu='kepi',pele='#C68A62',bigode=True,braco='apontar'),
      P(x=1130,y=1180,h=620,dir=-1,braco='cruzado',**PRETA),P(x=1260,y=1180,h=560,dir=-1,vestido='#5E8A72',coque=True,pele='#6E4029',cabelo='#1D1714',braco='cruzado')],cam=cam(1,1.03)),
  pl([cidade(19,casas=False,mata=False,sol=[1500,170,50]),T('casaMadeira',x=200,y=880,w=420,h=230,cor='#C9B48E'),T('caixaDagua',x=1300,y=880,esc=.6,cor='#8A9AA4'),
      P(x=1100,y=900,h=260,dir=1,paleto='#E9E4D8',camisa='#E9E4D8',calca='#E9E4D8',chapeu='kepi',braco='segurar'),T('balde',x=1180,y=905),T('escada',x=1240,y=900,h=300),
      P(x=760,y=920,h=250,dir=-1,paleto='#E9E4D8',camisa='#E9E4D8',calca='#E9E4D8',chapeu='kepi',braco='apontar'),T('letreiro',x=420,y=720,w=260,h=44,texto='INTERDITADO',cor='#E8C04A')],cam=cam(1,1.04))])
bloco("Em cada casa, os agentes procuravam qualquer água parada: tonéis, calhas entupidas, vasos de planta, garrafas. Jogavam petróleo nas caixas d'água e queimavam enxofre e piretro dentro dos cômodos para matar os mosquitos. Os doentes eram isolados atrás de telas.",[
  pl([cidade(67,casas=False,mata=False,sol=[1500,170,50]),T('barril',x=500,y=920,esc=1.4),T('barril',x=620,y=930,esc=1.2),T('balde',x=760,y=930),P(x=900,y=940,h=300,dir=-1,paleto='#E9E4D8',camisa='#E9E4D8',calca='#E9E4D8',chapeu='kepi',braco='segurar'),T('casaMadeira',x=1200,y=920,w=500,h=260,cor='#C9B48E')],cam=cam(1,1.05)),
  pl([F('interior',parede='#C9B79A',lambri='#6B4E34',piso='#5C4030'),T('fumaca',x=900,y=900,n=8,cor='#E9E4D8',esc=1.6),P(x=1300,y=1120,h=600,dir=-1,paleto='#E9E4D8',camisa='#E9E4D8',calca='#E9E4D8',chapeu='kepi',braco='cabeca')],cam=cam(1,1.06)),
  pl([F('hospital'),T('pacienteCama',x=400,y=900,esc=1.2),T('svg',d='<rect x="300" y="300" width="900" height="620" fill="#E9F0F2" opacity=".35"/>'+''.join(f'<rect x="{300+i*30}" y="300" width="2" height="620" fill="#9AA8AE" opacity=".5"/>' for i in range(31)))],cam=cam(1,1.04))])
bloco("Contra a peste, começou uma caçada aos ratos. O governo passou a pagar trezentos réis por cada rato entregue.",[
  pl([cidade(20,casas=False,mata=False,nuvens=False,sol=False,altCasas=[240,300]),T('fachada',cor='#C9B48E',y=1180,vaos=[dict(tipo='porta',x=300,w=260),dict(tipo='porta',x=1600,w=260)]),
      T('gaiola',x=960,y=900,n=4,esc=2.2),T('rato',x=-100,y=1060,mv=[900,0]),T('rato',x=-260,y=1080,mv=[1000,0]),T('rato',x=2000,y=1050,mv=[-800,0])],cam=cam(1,1.06)),
  pl([cidade(21,postes=[300,1600]),T('mesa',x=760,y=840,w=420,cor='#6B4E34'),P(x=1100,y=960,h=280,dir=-1,paleto='#3F3B38',camisa='#F0ECE4',calca='#3A3632',bigode=True,braco='segurar'),
      C(n=6,x0=100,x1=700,y=970,h=270,semente=31,dir=1,braco='segurar',jx=10,yv=6,sujo=.4),T('gaiola',x=900,y=840,n=3,esc=.8)],cam=cam(1,1.04),chamada=CH('300 RÉIS|POR <b>RATO</b>','A caçada contra a peste'))])
bloco("E o resultado foi um comércio inesperado: teve gente que começou a criar ratos só para vender ao governo.",[
  pl([F('interior',parede='#B8A88A',lambri='#5A3F2A',piso='#4A3020'),T('gaiola',x=500,y=900,n=4,esc=2),T('gaiola',x=1000,y=900,n=3,esc=2),T('gaiola',x=750,y=660,n=4,esc=2),
      P(x=1500,y=1120,h=600,dir=-1,braco='segurar',fala=True,camisa='#C9B79A',calca='#4A4540',pele='#A76F4B',chapeu='palha',bigode=True)],cam=cam(1,1.04,(900,560),(1000,560)))])
bloco("Em agosto de mil novecentos e quatro, uma charge do Jornal do Brasil zombava justamente disso: gente que criava ratos em casa só para receber a recompensa.",[
  pl([F('liso',cor='#EFE3C8'),T('svg',d='<rect x="300" y="80" width="1320" height="900" fill="none" stroke="#2A2420" stroke-width="6"/><text x="960" y="170" text-anchor="middle" font-family="Fraunces,serif" font-weight="700" font-size="58" fill="#2A2420">A CRIAÇÃO DE RATOS</text>'),
      T('gaiola',x=700,y=820,n=5,esc=2.4),P(x=1250,y=900,h=520,dir=-1,braco='segurar',fala=True,camisa='#E4D9C2',calca='#4A4540',pele='#A76F4B',chapeu='palha',bigode=True),T('tom',cor='#5A4A30',op=.1)],cam=cam(1.02,1.08),papel=dict(sup='Jornal do Brasil',titulo='11 de agosto de 1904'))])
bloco("Os jornais adoravam. As caricaturas mostravam Oswaldo Cruz como um general, comandando um exército de vassouras e seringas.",[
  pl([F('liso',cor='#EFE3C8'),T('svg',d='<rect x="300" y="80" width="1320" height="900" fill="none" stroke="#2A2420" stroke-width="6"/><text x="960" y="170" text-anchor="middle" font-family="Fraunces,serif" font-weight="700" font-size="64" fill="#2A2420">O GENERAL MATA-MOSQUITOS</text>'),
      P(x=960,y=900,h=560,dir=1,paleto='#2F3D55',camisa='#2F3D55',calca='#E9E4D8',chapeu='kepi',braco='apontar',bigode=True,pele='#E1B38A',cabelo='#2A1E18'),
      C(n=6,x0=420,x1=780,y=920,h=220,semente=40,dir=1,anda=True,uniforme=SAN,sinc=True,vel=0),T('tom',cor='#5A4A30',op=.12)],cam=cam(1.02,1.08))])
bloco("Mas nas ruas, a desconfiança crescia. Para muita gente, os agentes da saúde eram invasores que entravam sem pedir licença.",[
  pl([cidade(23,postes=[400,1500]),C(n=5,x0=-400,x1=300,y=960,h=160,semente=74,anda=True,dir=1,uniforme=SAN,sinc=True),C(n=9,x0=700,x1=1850,y=930,h=150,semente=75,braco='cruzado',dir=-1,mulheres=.4,fala=.5)],cam=cam(1,1.05,(1100,560),(900,560))),
  pl([T('fachada',cor='#BE9D92',y=1180,vaos=[dict(tipo='janela',x=600,w=240,y=150),dict(tipo='janela',x=1400,w=240,y=150)]),C(n=6,x0=380,x1=1540,y=1180,h=600,semente=76,braco='mix',dir=1,mulheres=.4,fala=.6,jx=40,yv=30)],cam=cam(1.02,1.06))])
# ---------------------------------------------------------------- IV
bloco("Mas os números davam razão a ele. As mortes por febre amarela, que tinham passado de novecentas em mil novecentos e dois, caíram ano após ano. Em mil novecentos e quatro, já eram algumas dezenas.",[
  pl([F('liso',cor='#1E2C48'),T('barras',dados=[['1902',984],['1903',584],['1904',48]],titulo='MORTES POR FEBRE AMARELA NO RIO',destaque=2)],cam=cam(1,1.03))])
bloco("Só que a vitória contra o mosquito tinha um preço: a cidade estava cansada de ter a casa invadida. E a próxima batalha seria muito mais difícil.",[
  pl([noiteC(76,lampioes=[400,1500],acesos=True),T('conversa',x=960,y=990,h=330,a=dict(**PRETA),b=dict(paleto='#3F3B38',camisa='#F0ECE4',calca='#3A3632',bigode=True,pele='#C68A62',chapeu='coco')),T('frente',tipo='poste',lado='esq'),NOITE],cam=cam(1.02,1.08)),
  pl([F('liso',cor='#C9B48E'),T('bracoVacina',x=1000,y=560,pele='#8A5438'),T('tom',cor='#1A1208',op=.2)],cam=cam(1,1.06),transicao='mergulho')])
bloco("Em mil novecentos e quatro, a varíola explodiu.",[
  pl([F('hospital'),T('pacienteCama',x=100,y=880,marcas=True),T('pacienteCama',x=560,y=880,marcas=True,pele='#8A5438'),T('pacienteCama',x=1020,y=880,marcas=True,pele='#E1B38A'),T('pacienteCama',x=1480,y=880,marcas=True,pele='#A76F4B'),
      P(x=900,y=1000,h=300,dir=-1,vestido='#F4F1EA',chapeu='touca',coque=True,pele='#E1B38A',anda=True)],cam=cam(1,1.04))],cartao=dict(num='IV',titulo='A lei'))
bloco("Só naquele ano, cerca de três mil e quinhentas pessoas morreram da doença no Rio de Janeiro.",[
  pl([F('liso',cor='#2A3346'),T('grade',x=230,y=330,cols=21,rows=7,gx=70,gy=88,destaques=list(range(0,147,2)))],cam=cam(1,1.02),papel=dict(sup='Varíola no Rio · 1904',titulo='Cerca de 3.500 mortos')),
  pl([F('campo',horizonte=620,ceu='nublado',sol=False,chao='#8A9A66'),T('cruzes',x=200,y=900,n=16,esp=100,semente=3),T('cruzes',x=150,y=1000,n=14,esp=120,semente=4,esc=1.3)],cam=cam(1.04,1.0))])
bloco("A varíola era uma das doenças mais temidas da história. Começava com febre alta e dores pelo corpo. Depois vinham as bolhas, que cobriam o rosto, as mãos, o corpo inteiro. Muitos doentes morriam, e boa parte dos sobreviventes ficava marcada para sempre, alguns cegos.",[
  pl([F('hospital'),T('pacienteCama',x=500,y=1000,marcas=True,esc=1.8,pele='#E1B38A'),T('tom',cor='#2A3030',op=.12)],cam=cam(1.04,1.12,(900,620),(860,600))),
  pl([cidade(79,ceu='nublado',sol=False),P(x=960,y=1200,h=860,dir=-1,braco='cabeca',**PRETA)],cam=cam(1,1.04))])
bloco("A vacina existia havia mais de um século. Mas era aplicada com uma lanceta, que arranhava a pele do braço, e quase ninguém queria tomar.",[
  pl([F('liso',cor='#C9B48E'),T('bracoVacina',x=1000,y=560,pele='#C68A62')],cam=cam(1,1.06)),
  pl([F('hospital'),P(x=700,y=1200,h=860,dir=1,vestido='#F4F1EA',chapeu='touca',coque=True,pele='#E1B38A',braco='segurar',item='<rect x="-3" y="40" width="6" height="30" fill="#C9CFD4"/>'),
      P(x=1250,y=1200,h=860,dir=-1,braco='cruzado',fala=True,**PRETA)],cam=cam(1,1.03))])
bloco("Ela tinha sido criada em mil setecentos e noventa e seis pelo inglês Edward Jenner, a partir da varíola das vacas. É daí que vem a própria palavra vacina, do latim vacca. No Rio, ela era produzida em bezerros, raspando o material das feridas dos animais.",[
  pl([F('campo',horizonte=620,sol=[1500,200,52],chao='#7E9A58'),T('cerca',x=0,y=900,w=1920),T('cavalo',x=900,y=960,esc=.8,cor='#E9E4D8'),P(x=1300,y=980,h=360,dir=-1,braco='segurar',paleto='#2F2A27',camisa='#F0ECE4',calca='#2F2A27',cabelo='#D8D2C8',pele='#F1CFB0')],cam=cam(1,1.04),chamada=CH('A VACINA|DA <b>VACA</b>','Edward Jenner, 1796')),
  pl([F('interior',parede='#E3DCC8',lambri='#7A8F84',piso='#8A6A4A'),T('mesa',x=600,y=800,w=800,cor='#E9E4D8'),T('svg',d='<g transform="translate(760 760)">'+''.join(f'<rect x="{i*90}" y="-80" width="34" height="80" fill="#C9DDE0" opacity=".85"/><rect x="{i*90}" y="-34" width="34" height="34" fill="#C9A97A"/>' for i in range(6))+'</g>'),P(x=1500,y=1100,h=620,dir=-1,braco='segurar',paleto='#E9E4D8',camisa='#E9E4D8',calca='#E9E4D8',bigode=True)],cam=cam(1,1.04))])
bloco("Corriam boatos de que ela transmitia outras doenças. Outros diziam que, feita a partir de um vírus de vaca, ela deixaria as pessoas com cara de boi.",[
  pl([cidade(41,casas=False,mata=False,nuvens=False,sol=False),T('fachada',cor='#D9C7B0',y=1180,vaos=[dict(tipo='porta',x=200,w=260,aberta=True),dict(tipo='janela',x=1700,w=240,y=200)]),
      C(n=4,x0=500,x1=1400,y=1180,h=640,semente=42,fala=1,braco='gesto',mulheres=.5,jx=30,yv=20)],cam=cam(1,1.04)),
  pl([F('liso',cor='#EFE3C8'),T('svg',d='<text x="960" y="160" text-anchor="middle" font-family="Fraunces,serif" font-weight="700" font-size="58" fill="#2A2420">A VACINA DA VACA</text>'),
      T('svg',d='<g transform="translate(700 860)"><ellipse cx="0" cy="-140" rx="180" ry="90" fill="#E9E4D8"/><ellipse cx="-60" cy="-160" rx="40" ry="30" fill="#4A3F33"/><ellipse cx="60" cy="-120" rx="50" ry="26" fill="#4A3F33"/><rect x="-150" y="-80" width="24" height="90" fill="#E9E4D8"/><rect x="120" y="-80" width="24" height="90" fill="#E9E4D8"/><rect x="-100" y="-70" width="24" height="80" fill="#D9D4C8"/><rect x="80" y="-70" width="24" height="80" fill="#D9D4C8"/><ellipse cx="220" cy="-190" rx="70" ry="50" fill="#E9E4D8"/><ellipse cx="260" cy="-180" rx="30" ry="22" fill="#D9A3A0"/><path d="M190,-235 l-10,-30 M240,-238 l10,-30" stroke="#C9B48E" stroke-width="10"/><circle cx="215" cy="-200" r="6" fill="#201B1A"/></g>'),
      P(x=1300,y=900,h=480,dir=-1,braco='cabeca',**PRETA),T('tom',cor='#5A4A30',op=.1)],cam=cam(1.02,1.06))])
bloco("E havia um medo ainda maior, alimentado pelos jornais de oposição. Espalhou-se a ideia de que os agentes da saúde entrariam nas casas e obrigariam as mulheres a mostrar braços, ombros e até as coxas a homens estranhos, enquanto os maridos estavam no trabalho. Numa sociedade obcecada pela honra da família, aquilo soava como uma invasão intolerável.",[
  pl([T('fachada',cor='#BE9D92',y=1180,vaos=[dict(tipo='porta',x=900,w=300,aberta=True),dict(tipo='janela',x=260,w=240,y=180),dict(tipo='janela',x=1560,w=240,y=180)]),
      P(x=600,y=1180,h=640,dir=1,paleto='#E9E4D8',camisa='#E9E4D8',calca='#E9E4D8',chapeu='kepi',pele='#C68A62',bigode=True,braco='apontar'),P(x=1250,y=1180,h=600,dir=-1,vestido='#5E8A72',coque=True,pele='#E1B38A',braco='cruzado')],cam=cam(1,1.04)),
  pl([noiteC(80,lampioes=[300,1500],acesos=True),T('conversa',x=960,y=990,h=330,a=dict(paleto='#3F3B38',camisa='#F0ECE4',calca='#3A3632',bigode=True,chapeu='coco'),b=dict(camisa='#C9B79A',calca='#4A4540',pele='#A76F4B',bigode=True)),T('frente',tipo='poste',lado='dir'),NOITE],cam=cam(1.02,1.08))])
bloco("Com tanto boato, a procura despencou. Em agosto, pouco mais de seis mil pessoas tinham se vacinado na cidade. No fim de outubro, eram pouco mais de mil.",[
  pl([F('liso',cor='#1E2C48'),T('barras',dados=[['AGOSTO',6036],['FIM DE OUTUBRO',1138]],titulo='VACINADOS NO RIO · 1904',destaque=1,w=900,x=510)],cam=cam(1,1.03))])
bloco("Oswaldo Cruz decidiu que não havia mais tempo para convencer ninguém.",[
  pl([F('interior',parede='#E3DCC8',lambri='#7A8F84',piso='#8A6A4A'),T('relogio',x=960,y=200,r=60),T('escrivaninha',x=760,y=900,lampada=True),P(x=600,y=1220,h=860,dir=1,braco='costas',cls='balanco',**OC)],cam=cam(1,1.04,(800,560),(860,560)))])
bloco("No dia trinta e um de outubro de mil novecentos e quatro, foi aprovada a lei que tornava a vacinação obrigatória.",[
  pl([F('tribunal'),C(n=10,x0=200,x1=1800,y=1000,h=260,semente=51,dir=1,elite=1,braco='mix',sentado=False,jx=20)],cam=cam(1,1.04),papel=dict(sup='31 de outubro de 1904',titulo='Lei da vacinação obrigatória'))])
bloco("A briga no Congresso foi feroz. O deputado Barbosa Lima apresentou mais de trinta emendas para atrasar a votação. E no Senado, um dos discursos mais inflamados contra a vacina foi feito justamente pelo ex-prefeito Barata Ribeiro, o mesmo que, onze anos antes, tinha derrubado o Cabeça de Porco.",[
  pl([F('tribunal'),C(n=8,x0=200,x1=1700,y=1000,h=260,semente=53,dir=1,elite=1,braco='mix',jx=20,fala=.5),P(x=1000,y=1060,h=380,dir=-1,braco='discursar',fala=True,**BRB)],cam=cam(1,1.05,(900,560),(1000,560)),placa=dict(nome='Barata Ribeiro',funcao='Senador',lado='esq')),
  pl([F('interior',parede='#D8CCB2'),T('mesa',x=360,y=760,w=1200,cor='#6B4E34'),T('jornal',x=700,y=300,nome='O ESTADO DE S. PAULO',manchete='O DISCURSO CONTRA A VACINA',rot=-2,esc=1.3),SEPIA],cam=cam(1.02,1.1))])
bloco("Até Rui Barbosa, um dos homens mais respeitados do país, se declarou contra a obrigatoriedade. E os positivistas, um grupo influente entre militares e engenheiros, diziam que o Estado não tinha o direito de mexer no corpo de ninguém.",[
  pl([F('escritorio'),T('estante',x=200,y=880,w=320,h=520),T('escrivaninha',x=900,y=900,lampada=True),P(x=1300,y=1220,h=820,dir=-1,braco='gesto',fala=True,cls='balanco',**RUI)],cam=cam(1,1.03),placa=dict(nome='Rui Barbosa',funcao='Senador',lado='esq')),
  pl([F('interior',parede='#C9B79A',lambri='#5A3A26',piso='#4A3020'),C(n=7,x0=200,x1=1700,y=1100,h=420,semente=54,dir=1,elite=.8,uniforme=CAD,braco='cruzado',jx=20)],cam=cam(1,1.04))])
bloco("Poucos dias depois, no dia cinco de novembro, a oposição fundou a Liga Contra a Vacina Obrigatória, numa reunião no Centro das Classes Operárias. O presidente da Liga era o senador e militar Lauro Sodré.",[
  pl([F('interior',parede='#C9B79A',lambri='#5A3A26',piso='#4A3020'),T('palanque',x=960,y=900,faixa='LIGA CONTRA A VACINA OBRIGATÓRIA',esc=1.2),
      P(x=1060,y=760,h=380,dir=-1,braco='discursar',fala=True,**LS),C(n=10,x0=100,x1=1800,y=1120,h=420,semente=52,dir=1,elite=.4,braco='mix',jx=30,yv=20)],cam=cam(1,1.04),placa=dict(nome='Lauro Sodré',funcao='Senador e militar',lado='dir'))])
bloco("Por trás da Liga havia mais do que convicção. Lauro Sodré e seus aliados, militares, monarquistas e políticos derrotados, queriam derrubar Rodrigues Alves. E a vacina era a bandeira perfeita.",[
  pl([noiteC(81,lampioes=[960],acesos=True),T('casaVaranda',x=500,y=880,w=900,h=300,cor='#D9C7B0'),C(n=5,x0=700,x1=1300,y=930,h=200,semente=82,dir=1,elite=.8,braco='mix',fala=.6),NOITE],cam=cam(1.04,1.12,(960,620),(980,640)))])
bloco("A obrigatoriedade, aliás, nem era novidade. O Brasil tinha leis de vacinação obrigatória desde os tempos do Império. Só que ninguém as cumpria, e ninguém as fiscalizava. Desta vez, o governo estava disposto a fiscalizar.",[
  pl([F('escritorio'),T('estante',x=1400,y=880,w=320,h=520),T('livro',x=700,y=700,esc=2.2),T('pergaminho',x=760,y=420,sup='DESDE O IMPÉRIO',titulo='LEIS DE VACINAÇÃO',sub='QUE NINGUÉM CUMPRIA',esc=.9)],cam=cam(1,1.05))])
bloco("E então, no dia nove de novembro, um jornal publicou o rascunho das regras da vacinação.",[
  pl([F('interior',parede='#D8CCB2'),T('mesa',x=360,y=760,w=1200,cor='#6B4E34'),T('jornal',x=700,y=300,nome='A NOTÍCIA',manchete='O REGULAMENTO DA VACINA',rot=-2,esc=1.35),SEPIA],cam=cam(1.02,1.12,(960,560),(960,500)),papel=dict(sup='9 de novembro de 1904',titulo='O regulamento vaza'))])
bloco("O texto era duro. Previa multas para quem se recusasse e dava aos agentes o poder de entrar nas casas para vacinar.",[
  pl([F('liso',cor='#EFE3C8'),T('svg',d='<g transform="translate(560 120) rotate(-1.5)"><rect width="800" height="860" fill="#F6EEDC" stroke="#C9B48E" stroke-width="4"/>'+''.join(f'<rect x="60" y="{150+i*48}" width="{620-(i*53)%180}" height="14" fill="#B8A888"/>' for i in range(14))+'<text x="400" y="90" text-anchor="middle" font-family="Fraunces,serif" font-weight="700" font-size="46" fill="#2A2420">REGULAMENTO</text><rect x="60" y="440" width="560" height="18" fill="#C9573A" opacity=".55"/><rect x="60" y="536" width="480" height="18" fill="#C9573A" opacity=".55"/></g>')],cam=cam(1.02,1.14,(960,540),(960,600))),
  pl([T('fachada',cor='#D9C7B0',y=1180,vaos=[dict(tipo='porta',x=900,w=300,aberta=True)]),P(x=700,y=1180,h=640,dir=1,paleto='#E9E4D8',camisa='#E9E4D8',calca='#E9E4D8',chapeu='kepi',pele='#E1B38A',bigode=True,braco='apontar'),P(x=1250,y=1180,h=620,dir=-1,braco='cruzado',fala=True,**PRETA)],cam=cam(1,1.04))])
bloco("Sem o comprovante de vacina, ninguém poderia se matricular na escola, conseguir emprego, viajar, casar ou votar.",[
  pl([F('salaAula',texto='MATRÍCULA'),P(x=900,y=1060,h=300,dir=1,crianca=True,camisa='#E4D9C2',pele='#8A5438',calca='#5A5148'),P(x=1300,y=1060,h=480,dir=-1,braco='apontar',paleto='#3F3B38',bigode=True)],p=.8,cam=cam(1,1.03)),
  pl([cidade(25,postes=[400,1500]),T('loja',x=760,y=760,w=420,texto='EMPREGOS'),C(n=7,x0=200,x1=700,y=960,h=160,semente=26,dir=1,braco='mix',jx=10)],p=.7,cam=cam(1,1.03)),
  pl([F('porto',semente=14),T('cais',y=900),T('navio',x=900,y=900,esc=.9),C(n=5,x0=200,x1=700,y=960,h=180,semente=27,dir=1,braco='cruzado',mulheres=.5)],p=.7,cam=cam(1,1.03)),
  pl([F('tribunal'),C(n=6,x0=300,x1=1600,y=1000,h=280,semente=28,dir=1,braco='cruzado',mulheres=.5,elite=.5)],p=.8,cam=cam(1,1.03))])
bloco("Para muita gente, aquilo foi a gota d'água.",[
  pl([cidade(29,ceu='tarde'),C(n=12,x0=0,x1=1900,y=950,h=170,semente=30,braco='mix',fala=.6,mulheres=.4,jx=40),C(n=6,x0=100,x1=1800,y=1060,h=260,semente=32,braco='cartaz',dir=-1,jx=60)],cam=cam(1,1.06),chamada=CH("A GOTA|<b>D'ÁGUA</b>",'9 de novembro de 1904'))])
# ---------------------------------------------------------------- V
noite_c=dict(ceu='poente',sol=[1500,420,60],corSol='#F2C48A',corNuvem='#D9A98A',morro1='#6A5A4A',morro2='#5A5040',coresMata=['#4A4A36','#545A3E'],chao='#A88A68')
bloco("No dia dez de novembro, estudantes e trabalhadores começaram a se reunir no centro da cidade.",[
  pl([cidade(42,**noite_c,lampioes=[300,1500],acesos=True),C(n=14,x0=-300,x1=1900,y=950,h=160,semente=43,anda=True,dir=1,mulheres=.3,elite=.3),POENTE],cam=cam(1,1.05))],
  cartao=dict(num='V',titulo='Seis dias de guerra'),local=dict(titulo='Centro do Rio',sub='10 de novembro de 1904'))
bloco("No começo, eram discursos e vaias. Grupos percorriam a Rua do Ouvidor gritando contra a vacina e contra o governo, e a polícia respondia a cavalo.",[
  pl([cidade(84,**noite_c,lampioes=[300,1500],acesos=True,escCasas=1.2),C(n=9,x0=100,x1=1300,y=990,h=190,semente=85,braco='erguido',fala=.8,mulheres=.2),T('cavalo',x=1700,y=1000,esc=.5,anda=True,vel=-80,cavaleiro=dict(paleto='#2F3D55',camisa='#2F3D55',calca='#E9E4D8',chapeu='kepi',bigode=True,pele='#C68A62')),POENTE],cam=cam(1,1.04,(900,560),(1000,560)),local=dict(titulo='Rua do Ouvidor',sub='10 de novembro'))])
bloco("No dia seguinte, a Liga marcou um comício no Largo de São Francisco. A polícia proibiu. A multidão foi assim mesmo.",[
  pl([F('largoSaoFrancisco',igrejaX=1300,igrejaEsc=.8),T('palanque',x=700,y=900,faixa='ABAIXO A VACINA',esc=.8),P(x=760,y=800,h=200,dir=1,braco='discursar',fala=True,**LS),
      C(n=16,x0=100,x1=1800,y=1010,h=200,semente=45,dir=-1,braco='mix',fileiras=2,jx=20),C(n=5,x0=300,x1=1500,y=1060,h=230,semente=46,braco='cartaz',dir=-1)],cam=cam(1,1.04),local=dict(titulo='Largo de São Francisco',sub='11 de novembro'))])
bloco("Quando a polícia avançou, o comício virou batalha.",[
  pl([F('largoSaoFrancisco',semente=47,igrejaX=1300,igrejaEsc=.8),C(n=8,x0=-700,x1=300,y=980,h=180,semente=48,anda='correr',dir=1,uniforme=SOL),C(n=10,x0=900,x1=1900,y=1000,h=180,semente=49,anda='correr',dir=1,mulheres=.3),
      T('pedraVoando',x0=1500,y0=860,x1=500,y1=880,alt=200,per=1.4),T('pedraVoando',x0=1700,y0=880,x1=700,y1=880,alt=240,per=1.7,ph=.4),T('poeira',x=600,y=980,n=4,esp=200)],cam=cam(1.02,1.08,(900,600),(1100,600)))])
bloco("No dia doze, uma multidão marchou até o Palácio do Catete. No dia treze, a cidade explodiu. Um jornal resumiu aquele domingo numa frase curta: houve de tudo ontem.",[
  pl([cidade(86,horizonte=520,base=760,casas=False,sol=[1500,200,52]),T('palacioCatete',x=400,y=780,esc=.9),C(n=16,x0=100,x1=1800,y=960,h=170,semente=87,braco='mix',fileiras=2,fala=.5,dir=-1,jx=20)],cam=cam(1,1.04),local=dict(titulo='Palácio do Catete',sub='12 de novembro')),
  pl([F('interior',parede='#D8CCB2'),T('mesa',x=360,y=760,w=1200,cor='#6B4E34'),T('jornal',x=700,y=300,nome='GAZETA DE NOTÍCIAS',manchete='HOUVE DE TUDO ONTEM',rot=2,esc=1.3),SEPIA],cam=cam(1.02,1.12),papel=dict(sup='14 de novembro de 1904',titulo='"Houve de tudo ontem"'))])
bloco("Nos dias seguintes, a revolta se espalhou pelo centro e pelos bairros operários.",[
  pl([F('mapa',mar='#1E2C48'),T('svg',d='<g transform="translate(560 140)"><path d="M0,0 L800,0 L800,800 L0,800Z" fill="#C9B48E"/>'+''.join(f'<rect x="{40+(i%8)*95}" y="{40+(i//8)*95}" width="80" height="80" fill="#B8A07E"/>' for i in range(64))+'</g>'),
      T('svg',d=''.join(f'<g transform="translate({600+(i*137)%760} {180+(i*211)%720})"><g data-a="piscar" data-ph="{i}"><circle r="28" fill="#D9602B" opacity=".55"/><circle r="10" fill="#F6D27A"/></g></g>' for i in range(14)))],cam=cam(1,1.08))])
bloco("Os revoltosos viravam bondes, arrancavam trilhos e quebravam os lampiões, tantos que a revolta também ficou conhecida como Quebra-Lampiões.",[
  pl([cidade(50,**noite_c,lampioes=[300,1600],acesos=True),T('bonde',x=820,y=960,esc=.8,rot=-14,cor='#4E5E4A'),T('fogo',x=990,y=900,esc=.9),T('fumaca',x=980,y=760,n=7,esc=1.2),
      C(n=7,x0=100,x1=700,y=990,h=160,semente=51,braco='erguido',cls='pular'),C(n=6,x0=1250,x1=1850,y=1000,h=160,semente=53,braco='arremessar',dir=-1),POENTE],cam=cam(1,1.05)),
  pl([cidade(54,**noite_c),T('trilhos',x=0,y=1000,arrancado=600),C(n=5,x0=300,x1=1500,y=1010,h=200,semente=55,braco='picareta',sujo=.4),POENTE],cam=cam(1,1.04)),
  pl([noiteC(56,lampioes=[]),T('lampiaoQuebrado',x=960,y=1040,inclina=-6,esc=2.4),P(x=1400,y=1060,h=420,dir=-1,braco='arremessar',chapeu='palha',pele='#8A5438'),T('pedraVoando',x0=1350,y0=700,x1=980,y1=480,alt=120,per=1.6),NOITE],chamada=CH('QUEBRA-|<b>LAMPIÕES</b>','Outro nome da revolta'),cam=cam(1.04,1.1,(960,560),(960,500)),papel=dict(sup='Apelido da revolta',titulo='Quebra-Lampiões'))])
bloco("No dia quatorze, a polícia já não dava conta. O governo convocou tropas do Exército e da Marinha, e os bombeiros foram para as ruas apagar os incêndios.",[
  pl([cidade(116,**noite_c,lampioes=[400,1500],acesos=True),C(n=14,x0=-1000,x1=600,y=990,h=170,semente=117,anda=True,dir=1,uniforme=SOL,fuzil=True,sinc=True,fileiras=2,jx=4),POENTE],cam=cam(1,1.04)),
  pl([cidade(118,**noite_c),T('fogo',x=700,y=880,esc=1.2),T('fumaca',x=700,y=720,n=7,esc=1.4),C(n=5,x0=900,x1=1500,y=990,h=180,semente=119,uniforme=MAR,braco='segurar',dir=-1),POENTE],cam=cam(1,1.05))])
bloco("Os alvos não eram aleatórios. As companhias de bonde, várias delas de capital estrangeiro, tinham aumentado as passagens. Os lampiões eram o símbolo da cidade nova. As delegacias e os postos de saúde eram o governo. E quem estava nas ruas eram estivadores, carroceiros, operários, ambulantes e desempregados, muitos deles expulsos dos cortiços pelo bota-abaixo.",[
  pl([AV(88,ceu='poente',sol=[1500,420,60],corSol='#F2C48A'),T('bonde',x=600,y=960,esc=.8,rot=-12,cor='#4E5E4A'),T('fogo',x=780,y=900,esc=.8),T('fumaca',x=760,y=760,n=6,esc=1.2),C(n=8,x0=1000,x1=1800,y=1000,h=170,semente=89,braco='arremessar',dir=-1),POENTE],cam=cam(1,1.05)),
  pl([cidade(90,**noite_c,lampioes=[400,1500],acesos=True),T('loja',x=760,y=760,w=420,texto='DELEGACIA',toldo='#2F3D55'),C(n=10,x0=100,x1=1800,y=980,h=170,semente=91,braco='arremessar',dir=1,sujo=.4),T('pedraVoando',x0=400,y0=880,x1=950,y1=640,alt=160,per=1.5),POENTE],cam=cam(1,1.05)),
  pl([cidade(92,**noite_c),C(n=4,x0=200,x1=1700,y=1120,h=600,semente=93,braco='mix',sujo=.5,fala=.4,jx=60,yv=30),POENTE],cam=cam(1.02,1.06))])
bloco("Cada bairro tinha a sua revolta. No centro, estudantes e caixeiros. Na Gamboa e na Saúde, estivadores e operários do porto. E nas esquinas, os capoeiras, que conheciam as ruas melhor do que qualquer policial.",[
  pl([cidade(120,**noite_c,escCasas=1),C(n=8,x0=200,x1=1700,y=1000,h=180,semente=121,braco='erguido',fala=.6,elite=.4),POENTE],cam=cam(1,1.04)),
  pl([F('porto',semente=122,ceu='poente',sol=[1500,420,60],corSol='#F2C48A'),T('cais',y=920),C(n=7,x0=200,x1=1500,y=980,h=190,semente=123,braco='mix',sujo=.5,sacos=.4),POENTE],cam=cam(1,1.04),local=dict(titulo='Gamboa',sub='Zona portuária')),
  pl([noiteC(124,lampioes=[960],acesos=True),P(x=760,y=1200,h=760,dir=1,braco='gesto',cls='pular',**PRETA),P(x=1180,y=1200,h=760,dir=-1,braco='gesto',cls='pular',fase=1.6,camisa='#C9B79A',calca='#4A4540',pele='#6E4029'),NOITE],cam=cam(1,1.04))])
bloco("No bairro da Saúde, perto do porto, as barricadas foram tão fortes que a região ganhou o apelido de Porto Arthur, uma referência a uma batalha que acontecia do outro lado do mundo, na guerra entre a Rússia e o Japão.",[
  pl([cidade(57,**noite_c,escCasas=.9),T('barricada',x=300,y=980,w=600,semente=5),T('barricada',x=1100,y=990,w=600,semente=6),C(n=8,x0=300,x1=1600,y=1000,h=170,semente=58,braco='mix',sujo=.4),POENTE],cam=cam(1,1.05),local=dict(titulo='Bairro da Saúde',sub='"Porto Arthur"'),chamada=CH('PORTO|<b>ARTHUR</b>','Apelido das barricadas da Saúde',de=4.0)),
  pl([MAPA([105,25,150,52],destaques={'JPN':'#C9573A','RUS':'#9AA3B2','CHN':'#B8A888','KOR':'#D9A441','PRK':'#D9A441'},rios=4,rotulos=['JPN','CHN','RUS'],marcadores=[dict(ll=[121.25,38.8],texto='PORTO ARTHUR',lado='esq')])],cam=cam(1,1.05),papel=dict(sup='1904',titulo='Guerra Russo-Japonesa'))])
bloco("Ali, um dos líderes era um homem conhecido como Prata Preta.",[
  pl([noiteC(59,lampioes=[400]),T('barricada',x=200,y=1080,w=900,semente=7,esc=1.4),P(x=1200,y=1200,h=860,dir=-1,braco='erguido',fala=True,**PRETA),POENTE],cam=cam(1,1.04),placa=dict(nome='Prata Preta',funcao='Líder das barricadas da Saúde',lado='esq'))])
bloco("E então, na noite do dia quatorze, a revolta tomou um rumo ainda mais perigoso.",[
  pl([noiteC(60,lampioes=[300,960,1620]),T('fumaca',x=1100,y=700,n=6,esc=1.3,cor='#2A2A2E'),NOITE],cam=cam(1.0,1.1),transicao='mergulho')])
# ---------------------------------------------------------------- VI
bloco("Na Escola Militar da Praia Vermelha, um grupo de oficiais aproveitou o caos para tentar derrubar o presidente.",[
  pl([F('baia',ceu='noite',sol=False,semente=23,paoX=1500),T('lua',x=500,y=160,r=34),T('escolaMilitar',x=60,y=880,esc=.85,cor='#D9D0BC'),T('chao',y=880,cor='#8A7A5E'),NOITE],cam=cam(1,1.04),local=dict(titulo='Praia Vermelha',sub='14 de novembro, noite'))],
  cartao=dict(num='VI',titulo='A noite da Escola Militar'))
bloco("Eram cerca de trezentos alunos. O general Silvestre Travassos depôs o comandante da escola, assumiu o controle e, ao lado do senador Lauro Sodré, preparou a marcha.",[
  pl([noiteC(94,lampioes=[960],acesos=True),T('escolaMilitar',x=260,y=900,esc=1),C(n=12,x0=300,x1=1600,y=1010,h=170,semente=95,dir=1,uniforme=CAD,fuzil=True,fileiras=2,jx=6,yv=4),NOITE],cam=cam(1,1.05),chamada=CH('A ESCOLA|<b>MILITAR</b>','~300 cadetes')),
  pl([noiteC(96,lampioes=[400]),P(x=700,y=1200,h=820,dir=1,braco='discursar',fala=True,**LS),C(n=6,x0=1100,x1=1800,y=1200,h=700,semente=97,dir=-1,uniforme=CAD,jx=60,yv=20),NOITE],cam=cam(1,1.03))])
bloco("Liderados pelo general Silvestre Travassos, centenas de cadetes saíram armados em direção ao Palácio do Catete.",[
  pl([noiteC(61,lampioes=[400,1400]),P(x=960,y=1200,h=860,dir=1,paleto='#2F3D55',camisa='#2F3D55',calca='#E9E4D8',chapeu='kepi',bigode=True,barba=True,cabelo='#8A8178',pele='#E1B38A',braco='apontar'),NOITE],cam=cam(1,1.03),placa=dict(nome='Silvestre Travassos',funcao='General do Exército',lado='esq')),
  pl([noiteC(62,lampioes=[300,960,1620]),C(n=14,x0=-1200,x1=500,y=980,h=170,semente=63,anda=True,dir=1,uniforme=CAD,fuzil=True,sinc=True,fileiras=2,jx=4,yv=4),NOITE],cam=cam(1,1.04))])
bloco("Na mesma hora, na Escola Militar de Realengo, outra tentativa de levante foi contida antes de começar pelo comandante da escola, o general Hermes da Fonseca.",[
  pl([noiteC(125,lampioes=[500,1400],acesos=True),T('escolaMilitar',x=260,y=880,esc=.9,cor='#D6CBB0'),C(n=8,x0=300,x1=1500,y=990,h=160,semente=126,dir=1,uniforme=CAD,braco='cruzado',fileiras=2),NOITE],cam=cam(1,1.04),local=dict(titulo='Realengo',sub='14 de novembro')),
  pl([noiteC(127,lampioes=[400]),P(x=960,y=1200,h=860,dir=-1,paleto='#2F3D55',camisa='#2F3D55',calca='#E9E4D8',chapeu='kepi',bigode=True,pele='#E1B38A',braco='cruzado'),NOITE],cam=cam(1,1.03),placa=dict(nome='Hermes da Fonseca',funcao='Comandante da Escola de Realengo',lado='dir'))])
bloco("No caminho, na escuridão da Rua da Passagem, eles deram de cara com as tropas do governo.",[
  pl([noiteC(64,lampioes=[960]),C(n=6,x0=200,x1=700,y=990,h=180,semente=65,dir=1,uniforme=CAD,braco='mirar'),C(n=6,x0=1250,x1=1750,y=990,h=180,semente=66,dir=-1,uniforme=SOL,braco='mirar'),NOITE],cam=cam(1,1.04),local=dict(titulo='Rua da Passagem',sub='Botafogo'))])
bloco("O tiroteio durou pouco. Os cadetes recuaram, o general foi ferido, e a tentativa de golpe terminou antes do amanhecer.",[
  pl([noiteC(67,lampioes=[960]),C(n=6,x0=200,x1=700,y=990,h=180,semente=65,dir=1,uniforme=CAD,braco='mirar'),C(n=6,x0=1250,x1=1750,y=990,h=180,semente=66,dir=-1,uniforme=SOL,braco='mirar'),
      *[T('tiro',x=300+i*90,y=900+(i%2)*6,dir=1,ph=i*.17) for i in range(6)],*[T('tiro',x=1180+i*90,y=900+(i%2)*6,dir=-1,ph=i*.21+.5) for i in range(6)],T('fumaca',x=960,y=880,n=6,cor='#5A5654'),NOITE],cam=cam(1.02,1.08)),
  pl([noiteC(68,lampioes=[]),C(n=8,x0=1500,x1=2200,y=990,h=170,semente=69,anda='correr',dir=-1,uniforme=CAD),T('fumaca',x=900,y=880,n=6,cor='#3A3A3E'),NOITE],cam=cam(1,1.04)),
  pl([F('campo',horizonte=620,ceu='amanhecer' if False else 'tarde',sol=[300,600,60],corSol='#F2C48A'),T('tom',cor='#3A2A20',op=.25),T('fumaca',x=1000,y=700,n=5,cor='#6A6460')],cam=cam(1,1.04))])
bloco("No Catete, conta-se que Rodrigues Alves recusou os conselhos para deixar o palácio e se abrigar num navio de guerra. Passou a noite ali, à espera.",[
  pl([noiteC(98,lampioes=[300,1600],acesos=True),T('palacioCatete',x=420,y=800,esc=.95),T('frente',tipo='arbustos',lado='ambos',cor='#1E2620'),NOITE],cam=cam(1.04,1.12,(960,560),(960,520))),
  pl([F('interior',parede='#D9C9A8',lambri='#5A3A26',piso='#4A3020'),T('janela',x=1200,y=200,w=360,h=480,noite=True),T('relogio',x=500,y=230,r=56),P(x=900,y=1220,h=860,dir=1,braco='costas',cls='balanco',**RA),T('tom',cor='#101318',op=.25)],cam=cam(1,1.04))])
bloco("De manhã, a Escola Militar foi cercada e fechada. Ela nunca mais voltaria a funcionar na Praia Vermelha.",[
  pl([F('baia',semente=99,ceu='nublado',sol=False,paoX=1500),T('escolaMilitar',x=60,y=880,esc=.85),T('chao',y=880,cor='#8A7A5E'),C(n=10,x0=200,x1=1600,y=980,h=160,semente=100,dir=-1,uniforme=SOL,fuzil=True,jx=20)],cam=cam(1,1.04))])
bloco("A vacina, que tinha sido o estopim, agora era quase um detalhe.",[
  pl([F('liso',cor='#C9B48E'),T('bracoVacina',x=1000,y=560,pele='#C68A62'),T('tom',cor='#1A1208',op=.3)],cam=cam(1.04,1.0),transicao='mergulho')])
# ---------------------------------------------------------------- VII
bloco("Com os militares derrotados, sobrou a Saúde. O bairro portuário, de ruas estreitas e ladeiras, virou uma fortaleza. As barricadas eram feitas de bondes virados, carroças, sacos de areia e pedras arrancadas do calçamento.",[
  pl([cidade(101,**noite_c,escCasas=1.1),T('barricada',x=200,y=990,w=900,semente=9,esc=1.2),T('bonde',x=1100,y=990,esc=.8,rot=-80,cor='#4E5E4A'),C(n=7,x0=300,x1=1500,y=1020,h=180,semente=102,braco='mix',sujo=.5),POENTE],cam=cam(1,1.05),local=dict(titulo='Saúde',sub='15 de novembro')),
  pl([T('camada',prof=.7,el=[cidade(103,**noite_c,escCasas=.9)]),T('barricada',x=500,y=1000,w=900,semente=10,esc=1.3),C(n=5,x0=600,x1=1300,y=1040,h=220,semente=104,braco='arremessar',dir=1),T('frente',tipo='multidao',lado='ambos',cor='#2A2420'),POENTE],cam=dict(z=[1.1,1.1],c=[[700,560],[700,560]],seguir=60))],
  cartao=dict(num='VII',titulo='Porto Arthur'))
bloco("No alto de uma delas, os revoltosos exibiam uma peça de artilharia que assustava a polícia. Quando as tropas finalmente chegaram perto, descobriram o que era: um poste de iluminação deitado sobre um carrinho de mão, apontado como um canhão.",[
  pl([noiteC(105,lampioes=[]),T('barricada',x=400,y=1000,w=1100,semente=11,esc=1.4),T('svg',d='<g transform="translate(900 820) rotate(-12)"><rect x="-260" y="-26" width="520" height="52" rx="10" fill="#2E2A28"/><circle cx="-260" cy="0" r="34" fill="#2E2A28"/></g>'),NOITE],cam=cam(1.0,1.1,(960,560),(900,640))),
  pl([cidade(106,ceu='nublado',sol=False),T('svg',d='<g transform="translate(900 980)"><rect x="-120" y="-60" width="240" height="60" fill="#6B4E34"/><circle cx="-90" cy="0" r="26" fill="#2E2A28"/><circle cx="90" cy="0" r="26" fill="#2E2A28"/><g transform="rotate(-14)"><rect x="-300" y="-110" width="560" height="34" rx="8" fill="#3A3532"/><rect x="230" y="-140" width="60" height="90" fill="#3A3532"/><rect x="236" y="-134" width="48" height="60" fill="#E7C77A" opacity=".6"/></g></g>'),
      C(n=4,x0=1300,x1=1800,y=1000,h=200,semente=107,dir=-1,uniforme=SOL,fuzil=True,braco='apontar')],cam=cam(1.04,1.1),chamada=CH('O CANHÃO|DE <b>MENTIRA</b>','Um poste num carrinho de mão'))])
bloco("O governo cercou o bairro por terra e posicionou navios da Marinha na baía, com os canhões virados para a Saúde.",[
  pl([F('baia',semente=108,ceu='nublado',sol=False,paoX=1700,paoEsc=.8),T('navio',x=600,y=820,esc=.7,cor='#5E6A78'),T('navio',x=1200,y=800,esc=.5,cor='#5E6A78')],cam=cam(1,1.05)),
  pl([cidade(109,ceu='nublado',sol=False),C(n=12,x0=-900,x1=700,y=990,h=170,semente=110,anda=True,dir=1,uniforme=SOL,fuzil=True,sinc=True,fileiras=2,jx=4)],cam=cam(1,1.04))])
bloco("No dia dezessete de novembro, às nove da manhã, Prata Preta foi preso. Seu nome verdadeiro era Horácio José da Silva, estivador e capoeirista. Quando o pegaram, fora das trincheiras, ele carregava dois revólveres, uma faca e uma navalha.",[
  pl([cidade(111,ceu='nublado',sol=False,escCasas=1.1),C(n=3,x0=500,x1=900,y=1100,h=520,semente=112,dir=1,uniforme=SOL,fuzil=True),P(x=1250,y=1110,h=560,dir=-1,braco='costas',**PRETA)],cam=cam(1,1.04),placa=dict(nome='Horácio José da Silva',funcao='"Prata Preta" · estivador e capoeirista',lado='dir'),papel=dict(sup='17 de novembro de 1904',titulo='9 horas da manhã')),
  pl([F('liso',cor='#C9B48E'),T('svg',d='<g transform="translate(960 560)"><g transform="translate(-420 0) rotate(-8)"><rect x="-130" y="-20" width="200" height="40" rx="8" fill="#2E2A28"/><rect x="40" y="-20" width="50" height="90" rx="10" fill="#5A3F2A"/></g><g transform="translate(-60 40) rotate(6)"><rect x="-130" y="-20" width="200" height="40" rx="8" fill="#2E2A28"/><rect x="40" y="-20" width="50" height="90" rx="10" fill="#5A3F2A"/></g><g transform="translate(250 -40) rotate(-20)"><polygon points="-150,-14 110,-6 110,6 -150,14" fill="#C9CFD4"/><rect x="110" y="-14" width="90" height="28" rx="6" fill="#4A3326"/></g><g transform="translate(470 60) rotate(14)"><path d="M-120,-10 L80,-16 Q100,0 80,16 L-120,10Z" fill="#DADFE3"/><rect x="-200" y="-12" width="90" height="24" rx="6" fill="#2E2A28"/></g></g>')],cam=cam(1,1.06))])
bloco("Com a queda de Porto Arthur, a revolta chegou ao fim.",[
  pl([cidade(113,ceu='tarde',sol=[300,500,60],corSol='#F2C48A'),T('barricada',x=600,y=1000,w=800,semente=12),T('fumaca',x=900,y=860,n=5,cor='#6A6460'),T('tom',cor='#3A2A20',op=.2)],cam=cam(1.04,1.0),transicao='mergulho')])
bloco("No dia dezesseis de novembro, o governo decretou estado de sítio. No mesmo dia, suspendeu a obrigatoriedade da vacina.",[
  pl([cidade(70,ceu='nublado',sol=False,corNuvem='#D8D8D2'),C(n=6,x0=300,x1=1700,y=950,h=160,semente=71,dir=1,uniforme=SOL,fuzil=True,jx=30)],cam=cam(1,1.04),papel=dict(sup='16 de novembro de 1904',titulo='Estado de sítio')),
  pl([F('interior',parede='#D8CCB2'),T('mesa',x=360,y=760,w=1200,cor='#6B4E34'),T('jornal',x=700,y=300,nome='A NOTÍCIA',manchete='VACINA NÃO É MAIS OBRIGATÓRIA',rot=2,esc=1.35),SEPIA],cam=cam(1.02,1.1))],
  cartao=dict(num='VIII',titulo='O preço'))
bloco("Mas a repressão continuou.",[
  pl([noiteC(72,lampioes=[400,1500]),C(n=7,x0=-600,x1=400,y=980,h=170,semente=73,anda=True,dir=1,uniforme=SOL,fuzil=True,sinc=True),NOITE],cam=cam(1,1.04))])
bloco("A polícia passou dias fazendo batidas nos bairros pobres, prendendo não só revoltosos, mas desempregados, ambulantes e qualquer um considerado suspeito.",[
  pl([cidade(40,casas=False,mata=False,sol=False),T('cortico',x=-60,y=780,w=2040,h=420),C(n=4,x0=200,x1=700,y=960,h=300,semente=74,dir=1,uniforme=SOL,fuzil=True),C(n=5,x0=1000,x1=1700,y=950,h=290,semente=75,dir=-1,braco='cabeca',mulheres=.3)],cam=cam(1,1.04)),
  pl([cidade(76,ceu='nublado',sol=False),C(n=8,x0=-300,x1=800,y=960,h=170,semente=77,anda=True,dir=1,sujo=.5,braco='costas'),C(n=4,x0=-400,x1=900,y=1020,h=190,semente=78,anda=True,dir=1,uniforme=SOL,fuzil=True)],cam=cam(1,1.04))])
bloco("Muitos dos presos nunca foram julgados. Eram levados para a Ilha das Cobras sem processo, e de lá, para os porões dos navios.",[
  pl([F('baia',semente=128,ceu='nublado',sol=False,paoX=1700,paoEsc=.8),T('barco',x=-200,y=860,esc=.8,vel=60),T('ilhaForte',x=1300,y=780,esc=.7)],cam=cam(1,1.04)),
  pl([F('interior',parede='#7A7066',lambri='#5A524A',piso='#3A3430'),T('svg',d=''.join(f'<rect x="{200+i*80}" y="100" width="14" height="900" fill="#2A2624"/>' for i in range(20))),C(n=6,x0=300,x1=1600,y=1060,h=420,semente=129,braco='cabeca',sujo=.5,jx=60,yv=20),T('tom',cor='#101318',op=.25)],cam=cam(1,1.04))])
bloco("O saldo oficial foi de trinta mortos, cento e dez feridos e novecentos e quarenta e cinco presos na Ilha das Cobras.",[
  pl([F('baia',semente=24,ceu='nublado',sol=False,paoX=1700,paoEsc=.8),T('ilhaForte',x=900,y=760,esc=1.1)],cam=cam(1,1.05),local=dict(titulo='Ilha das Cobras',sub='Baía de Guanabara')),
  pl([F('liso',cor='#2A3346'),T('pergaminho',x=560,y=540,sup='SALDO OFICIAL',titulo='30',sub='MORTOS',esc=1.1),T('pergaminho',x=1360,y=540,sup='SALDO OFICIAL',titulo='110',sub='FERIDOS',esc=1.1)],cam=cam(1,1.03)),
  pl([F('liso',cor='#2A3346'),T('pergaminho',x=960,y=540,sup='PRESOS NA ILHA DAS COBRAS',titulo='945',sub='PESSOAS',esc=1.4)],cam=cam(1,1.03))])
bloco("Desses, quatrocentos e sessenta e um foram colocados em navios e mandados para o Acre, a milhares de quilômetros dali, na fronteira da Amazônia.",[
  pl([F('porto',ceu='nublado',sol=False,semente=15),T('navio',x=900,y=1000,esc=1.4),T('cais',y=1000),C(n=6,x0=-100,x1=900,y=1070,h=420,semente=85,dir=1,anda=True,sujo=.6,jx=40,yv=30),
      P(x=1560,y=1100,h=560,dir=-1,paleto='#2F3D55',camisa='#2F3D55',calca='#E9E4D8',chapeu='kepi',pele='#C68A62',bigode=True,fuzil=True)],cam=cam(1,1.04)),
  pl([MAPA([-80,-35,-30,8],destaques={'BRA':'#D9A441'},estados={'AC':'#C9573A','RJ':'#C9573A'},rios=5,rotulos=['BRA','PER','BOL'],rotas=[dict(pts=[RIO,[-39,-14],[-35,-6],[-44,-1.5],[-50,-.5],[-56,-3],[-60,-3.2],[-64,-6],[-67.8,-9.9]],de=.5,ate=5)],
      marcadores=[dict(ll=RIO,texto='RIO DE JANEIRO'),dict(ll=[-67.8,-9.9],texto='ACRE',lado='esq')])],cam=cam(1,1.1,(960,560),(800,500)),papel=dict(sup='Deportados',titulo='461 pessoas')),
  pl([F('floresta',rio=200,horizonte=440,ceu='nublado',sol=False),T('vapor',x=-300,y=760,esc=.6,vel=50)],cam=cam(1,1.04))])
bloco("Boa parte deles foi embarcada no navio Itaipava. No Acre, foram largados nos seringais e obrigados a trabalhar na extração da borracha. Não por acaso, historiadores chamariam esse destino de Sibéria tropical.",[
  pl([F('floresta',rio=200,horizonte=440,ceu='nublado',sol=False),T('vapor',x=2100,y=760,esc=.6,vel=-50),T('neblina',y=500,n=4)],cam=cam(1,1.04),chamada=CH('A SIBÉRIA|<b>TROPICAL</b>','O degredo no Acre')),
  pl([F('mata'),T('seringueira',x=700,y=980,esc=1.4),C(n=3,x0=1000,x1=1600,y=1000,h=330,semente=114,braco='picar',sujo=.6,chapeu='palha',dir=-1)],cam=cam(1,1.04))])
bloco("Já os cadetes da Escola Militar, e o próprio Lauro Sodré, acabaram anistiados pouco tempo depois.",[
  pl([F('tribunal'),C(n=8,x0=200,x1=1700,y=1000,h=260,semente=115,dir=1,uniforme=CAD,braco='cruzado',jx=20),P(x=1650,y=1000,h=280,dir=-1,braco='gesto',**LS)],cam=cam(1,1.04))])
bloco("Prata Preta estava entre eles.",[
  pl([F('porto',ceu='nublado',sol=False,semente=16),T('navio',x=600,y=1060,esc=1.8),P(x=1200,y=1150,h=760,dir=-1,braco='costas',**PRETA)],cam=cam(1.02,1.06),transicao='mergulho')])
# ---------------------------------------------------------------- EPÍLOGO
bloco("Quatro anos depois, em mil novecentos e oito, uma nova epidemia de varíola atingiu o Rio de Janeiro. Desta vez, a estatística oficial registrou mais de nove mil mortes por varíola na capital.",[
  pl([cidade(63,ceu='nublado',sol=False),C(n=5,x0=300,x1=1500,y=950,h=150,semente=90,anda=True,dir=-1,mulheres=.4)],cam=cam(1,1.04),local=dict(titulo='Rio de Janeiro',sub='1908')),
  pl([F('liso',cor='#2A3346'),T('pergaminho',x=960,y=540,sup='VARÍOLA · 1908',titulo='9.046',sub='MORTOS',esc=1.4)],cam=cam(1,1.03),chamada=CH('VARÍOLA,|<b>1908</b>','A pior epidemia da história do Rio',de=.8))],cartao=dict(num='IX',titulo='Quatro anos depois'))
bloco("E as filas se formaram sozinhas. Sem lei e sem polícia, a população procurou os postos de vacinação.",[
  pl([cidade(64,casas=False,sol=[320,180,56]),T('casario',y=930,semente=63,x0=-120,x1=1200,h=[180,260]),T('sobrado',x=1240,y=930,w=620,h=300,cor='#F0E5D6'),T('letreiro',x=1550,y=660,w=460,h=54,texto='POSTO DE VACINAÇÃO'),
      C(n=14,x0=60,x1=1180,y=940,h=150,semente=91,dir=1,mulheres=.4,braco='mix',jx=12,yv=8,fileiras=2),P(x=1360,y=935,h=150,dir=-1,vestido='#F4F1EA',chapeu='touca',coque=True,braco='segurar')],cam=cam(1,1.04)),
  pl([F('hospital'),P(x=780,y=1240,h=900,dir=1,vestido='#F4F1EA',chapeu='touca',coque=True,braco='segurar',cls='balanco',pele='#E1B38A'),P(x=1220,y=1240,h=900,dir=-1,braco='segurar',cls='balanco',fase=1.2,**PRETA)],cam=cam(1,1.03))])
bloco("Oswaldo Cruz viveu para ver essa virada. Em mil novecentos e sete, a campanha contra a febre amarela rendeu a ele uma medalha de ouro num congresso internacional de higiene em Berlim. O laboratório de Manguinhos ganhou o nome dele e virou um dos centros de pesquisa mais importantes do mundo. Ele morreu em mil novecentos e dezessete, com apenas quarenta e quatro anos.",[
  pl([MAPA([-60,-30,30,60],destaques={'DEU':'#D9A441','BRA':'#D9A441'},rios=False,rotulos=['DEU','BRA'],rotas=[dict(pts=[RIO,[-30,-5],[-20,20],[-10,42],[0,48],[13.4,52.5]],tracejado=True,de=.4,ate=3)],marcadores=[dict(ll=[13.4,52.5],texto='BERLIM, 1907')])],cam=cam(1,1.05)),
  pl([F('campo',horizonte=600,sol=[1500,200,52],chao='#7E9A58'),T('palacio',x=560,y=860,w=800,cor='#E6C9B0'),T('arvore',x=360,y=860,r=60),T('arvore',x=1560,y=860,r=60)],cam=cam(1,1.05),local=dict(titulo='Instituto Oswaldo Cruz',sub='Manguinhos')),
  pl([F('interior',parede='#E3DCC8',lambri='#7A8F84',piso='#8A6A4A'),T('quadro',x=760,y=180,w=400,h=260),P(x=960,y=1240,h=900,dir=-1,braco='cruzado',cls='balanco',**OC)],cam=cam(1,1.03))])
bloco("A varíola continuou circulando no Brasil por décadas. O último caso no país foi registrado em mil novecentos e setenta e um. E em mil novecentos e oitenta, a Organização Mundial da Saúde declarou a doença erradicada do planeta. Até hoje, é a única doença humana eliminada da Terra, e isso foi feito com vacina.",[
  pl([F('liso',cor='#1E2C48'),T('svg',d='<text x="960" y="560" text-anchor="middle" font-family="Fraunces,serif" font-weight="700" font-size="180" fill="#D9A441">1980</text><text x="960" y="660" text-anchor="middle" font-family="Barlow Condensed,sans-serif" font-weight="800" font-size="56" letter-spacing="8" fill="#F4F1EA">VARÍOLA ERRADICADA</text>')],cam=cam(1,1.04)),
  pl([T('terra',semente=3,cx=960,cy=560,r=380,cor='#9FB38A') if False else MAPA([-170,-58,190,80],destaques={},rios=False,cores=dict(terra='#9FB38A',mar='#1E2C48',borda='#7E9A6A'))],cam=cam(1.0,1.08))])
bloco("Hoje, a vacinação é tão comum que fica difícil imaginar uma cidade em guerra por causa dela.",[
  pl([cidade(130,sol=[1500,200,54]),C(n=10,x0=100,x1=1800,y=960,h=160,semente=131,anda=True,mulheres=.5,criancas=.3)],cam=cam(1.04,1.0))])
bloco("Para os moradores dos cortiços, a vacina chegou junto com o despejo, o aluguel caro, a multa e a polícia na porta. Não é difícil entender por que, para muitos deles, ela parecia mais uma agressão do que um remédio.",[
  pl([cidade(132,casas=False,mata=False,sol=False),T('cortico',x=-60,y=780,w=2040,h=420),C(n=5,x0=200,x1=1700,y=960,h=300,semente=133,braco='cruzado',mulheres=.5,criancas=.2,sujo=.3)],cam=cam(1,1.05)),
  pl([T('fachada',cor='#BE9D92',y=1180,vaos=[dict(tipo='porta',x=900,w=300,aberta=True)]),C(n=3,x0=500,x1=800,y=1180,h=620,semente=134,uniforme=SOL,fuzil=True),P(x=1250,y=1180,h=620,dir=-1,braco='cruzado',vestido='#5E8A72',coque=True,pele='#6E4029')],cam=cam(1,1.04))])
bloco("A Revolta da Vacina não foi só sobre uma agulha. Foi sobre uma cidade que mudou rápido demais, e sobre um povo que sentiu que essa mudança estava sendo feita contra ele.",[
  pl([cidade(99,altCasas=[320,400],largCasas=[260,340],cores=['#F0E5D6','#E9DCC4','#E4D6BD','#D9C7B0'],telhados=0,lampioes=[180,560,940,1320,1700],ceu='tarde'),C(n=8,x0=100,x1=1800,y=930,h=130,semente=95,anda=True,elite=.6,mulheres=.5)],cam=cam(1.04,1.0)),
  pl([cidade(70,casas=False,mata=False,horizonte=640,base=980,amp=320,ceu='poente',sol=[1500,420,60],corSol='#F2C48A',corNuvem='#D9A98A'),
      T('svg',d=''.join(f'<g transform="translate({600+i*90} {700-((i*37)%5)*40-i*20})"><rect x="0" y="-60" width="80" height="60" fill="{["#B89463","#A88A6A","#C9A97A","#8A7A62"][i%4]}"/><polygon points="-6,-60 40,-90 86,-60" fill="#7A6A5A"/><rect x="30" y="-36" width="18" height="36" fill="#E7C77A"/></g>' for i in range(9))),POENTE],cam=cam(1.0,1.12,(960,540),(1100,500)))])
bloco("Mais de cem anos depois, a pergunta continua no ar: como convencer uma população inteira a confiar na ciência, quando ela não confia em quem governa?",[
  pl([noiteC(135,lampioes=[300,960,1620],acesos=True),C(n=10,x0=100,x1=1800,y=980,h=160,semente=136,anda=True,dir=1,mulheres=.5),NOITE],cam=cam(1,1.1,(960,560),(960,480)))])
# cortes de aproximação: blocos longos ganham um plano mais fechado da mesma cena (ritmo ~7 s por plano, como na referência)
def cortes(B,palavras_por_plano=19):
    import copy
    for b in B:
        n=len(b['texto'].split());ps=b['planos']
        while n/len(ps)>palavras_por_plano:
            cand=[p for p in ps if any(e.get('t') in ('pessoa','multidao','conversa','bonde','bondeBurro','tilburi','barricada','cavalo') for e in p['el']) and not p.get('_corte')]
            if not cand:break
            base=max(cand,key=lambda p:sum(1 for e in p['el'] if e.get('t') in ('pessoa','multidao')))
            q=copy.deepcopy(base);[q.pop(k,None) for k in ('local','placa','papel','chamada','pergunta','transicao')]
            xs=[e.get('x',(e.get('x0',0)+e.get('x1',0))/2) for e in q['el'] if e.get('t') in ('pessoa','multidao','conversa','barricada','bonde','bondeBurro','tilburi','cavalo')]
            ys=[e.get('y',900) for e in q['el'] if e.get('t') in ('pessoa','multidao','conversa','barricada')]
            cx=min(max(sum(xs)/len(xs),600),1320);cy=min(max(sum(ys)/max(len(ys),1)-260,420),660);z=1.42 if len(ps)%2 else 1.3
            q['cam']=dict(z=[z,z+.05],c=[[cx-30,cy],[cx+30,cy]]);q['_corte']=1;base['_corte']=1
            ps.insert(ps.index(base)+1,q)
        for p in ps:p.pop('_corte',None)
cortes(B)
json.dump(dict(titulo='A Revolta da Vacina',canal='Curva de Nível',blocos=B),open('blocos-revolta-longa.json','w'),ensure_ascii=False,indent=1)
print(len(B),'blocos',sum(len(b['planos']) for b in B),'planos',sum(len(b['texto']) for b in B),'caracteres')
