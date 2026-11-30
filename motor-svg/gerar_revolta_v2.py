"""A Revolta da Vacina — versão 2 (molde novo de narração, voz Adam Narrador).
Reaproveita os blocos e planos de gerar_revolta_longa.py e reorganiza no molde medido em estrutura-narrativa-medida.json:
abertura fria -> 5 perguntas-gancho -> promessa + arco -> 11 capítulos que terminam em gancho -> capítulo "hoje" ->
fecho espelhado -> pedidos. Saída: blocos-revolta-v2.json (depois: python montar.py blocos-revolta-v2.json)."""
import copy, json, os
AQUI = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(AQUI, 'gerar_revolta_longa.py'), encoding='utf-8').read()
corte = src.index('# cortes de aproximação')
ns = {}
exec(src[:corte], ns)                       # blocos antigos em ns['B'] + funções de cena (pl, cam, F, T, P, C, noiteC, cidade...)
exec(src[corte:src.index('cortes(B)')], ns)  # função cortes()
OLD = ns['B']
pl, cam, F, T, P, C, noiteC, cidade, AV, MAPA, CH, PG = (ns[k] for k in ('pl', 'cam', 'F', 'T', 'P', 'C', 'noiteC', 'cidade', 'AV', 'MAPA', 'CH', 'PG'))
NOITE, POENTE, SEPIA, SOL, PRETA = ns['NOITE'], ns['POENTE'], ns['SEPIA'], ns['SOL'], ns['PRETA']

N = []
def O(i, texto=None, planos=None, pergunta=None, mais=(), **cab):
    """bloco antigo nº i (1 a 113) com texto novo opcional; tira cartões e perguntas antigas; 'mais' = juntar planos de outros blocos"""
    b = copy.deepcopy(OLD[i - 1]); b.pop('cartao', None)
    for j in mais: b['planos'] += copy.deepcopy(OLD[j - 1]['planos'])
    for p in b['planos']: p.pop('pergunta', None)
    if planos is not None: b['planos'] = [b['planos'][k] for k in planos]
    if texto: b['texto'] = texto
    if pergunta: b['planos'][0]['pergunta'] = PG(pergunta, .3)
    b.update(cab); N.append(b); return b
def NV(texto, planos, **cab):
    b = dict(texto=texto, planos=planos, **cab); N.append(b); return b
def PL(i, k=0, **mud):
    """cópia do plano k do bloco antigo i (para montar blocos novos com cenas que já existem)"""
    p = copy.deepcopy(OLD[i - 1]['planos'][k]); [p.pop(x, None) for x in ('pergunta', 'chamada', 'placa', 'papel', 'local')]
    p.update(mud); return p
def cap(num, titulo, b): b['cartao'] = dict(num=num, titulo=titulo)

# ============================================================ ABERTURA FRIA (0:00–0:25)
O(1, "Rio de Janeiro, novembro de mil novecentos e quatro. O centro da capital do Brasil passa noites inteiras no escuro.")
O(2, "Os lampiões foram quebrados, um por um. Há bondes tombados no meio das ruas, alguns ainda pegando fogo, e trilhos arrancados do chão.")
O(3, "Nas esquinas, homens e mulheres empilham pedras do calçamento, carroças e sacos de areia. Do outro lado, a polícia, a cavalaria e o Exército.", mais=[4])
O(5, "Durante seis dias, a cidade vive uma guerra. E o motivo, pelo menos o que estava nos jornais, é uma vacina.", mais=[6])
# ============================================================ PERGUNTAS-GANCHO (0:25–1:00)
NV("Como um poste de iluminação, deitado num carrinho de mão, virou o canhão mais temido da cidade?",
   [PL(93, 0, pergunta=PG('COMO UM POSTE VIROU <b>CANHÃO</b>?', .2))])
NV("Quem era Prata Preta, o estivador que segurou a polícia por dias numa barricada do porto?",
   [PL(81, 0, pergunta=PG('QUEM ERA <b>PRATA PRETA</b>?', .2))])
NV("Como quatrocentas e sessenta e uma pessoas foram parar no Acre, do outro lado do país?",
   [PL(7, 2, pergunta=PG('COMO <b>461 PESSOAS</b> FORAM PARAR NO ACRE?', .2))])
NV("A revolta foi mesmo só por causa de uma agulha? E o que aconteceu quando a varíola voltou, quatro anos depois?",
   [PL(8, 0, pergunta=PG('FOI MESMO SÓ POR <b>UMA VACINA</b>?', .2)), PL(106, 0, pergunta=PG('E QUANDO A DOENÇA <b>VOLTOU</b>?', .2))])
# ============================================================ PROMESSA + ARCO
NV("Até o fim deste vídeo, cada uma dessas perguntas vai ter resposta. Do lampião quebrado à fila da vacina.",
   [PL(8, 1)])

# ============================================================ I — RIO DE JANEIRO, 1902
b = O(9, "Rio de Janeiro, mil novecentos e dois. A capital da República é a maior cidade do país, e uma das mais doentes do mundo.", mais=[10]); cap('I', 'Rio de Janeiro, 1902', b)
O(11); O(12); O(13); O(14); O(15); O(16); O(17); O(18); O(19)
O(20, "E as autoridades já tinham tentado resolver o problema na marra. Em mil oitocentos e noventa e três, o prefeito Barata Ribeiro mandou derrubar o maior cortiço da cidade, o Cabeça de Porco, onde viviam centenas de pessoas. Guarde esse nome, Barata Ribeiro. Ele ainda vai voltar nesta história.")
NV("Dez anos depois, a cidade ia ser posta abaixo de novo. Só que agora, quarteirão por quarteirão.", [PL(28, 0)])

# ============================================================ II — O BOTA-ABAIXO
b = O(21, "Em novembro de mil novecentos e dois, toma posse um novo presidente, com uma promessa: sanear e modernizar a capital. O nome dele é Rodrigues Alves."); cap('II', 'O bota-abaixo', b)
O(22); O(23); O(24); O(25); O(26); O(27); O(28); O(29); O(30); O(31); O(32)
NV("A Guerra de Canudos, aliás, dava um vídeo inteiro. Se você quer esse, avisa nos comentários.", [PL(32, 1)])
O(33); O(34); O(35); O(36)
NV("E, enquanto as picaretas derrubavam a cidade velha, um médico de trinta anos se preparava para entrar nas casas que sobraram.", [PL(37, 0)])

# ============================================================ III — O MATA-MOSQUITOS
b = O(37, "Para cuidar da saúde, Rodrigues Alves chamou um médico jovem, que tinha estudado no Instituto Pasteur, em Paris."); cap('III', 'O mata-mosquitos', b)
O(38); O(39); O(40); O(41); O(42); O(43); O(47); O(48)
O(49)
NV("Mas o mosquito não era o único inimigo. A cidade também estava cheia de ratos.", [PL(44, 0)])

# ============================================================ IV — 300 RÉIS POR RATO
b = O(44, "A peste bubônica chegava pelo porto, com os ratos dos navios. E, contra a peste, Oswaldo Cruz abriu uma caçada: o governo passou a pagar trezentos réis por cada rato entregue."); cap('IV', '300 réis por rato', b)
O(45); O(46)
O(50, "A estratégia funcionava. Mas tinha um preço: a cidade estava cansada de ter a casa invadida. E a próxima batalha seria muito mais difícil.")

# ============================================================ V — A VARÍOLA
b = O(51, "Em mil novecentos e quatro, a varíola explodiu no Rio de Janeiro."); cap('V', 'A varíola', b)
O(52); O(53); O(54); O(55); O(56); O(57); O(58)
O(59, "Oswaldo Cruz decidiu que não havia mais tempo para convencer ninguém. A vacina ia ser obrigatória.")

# ============================================================ VI — A LEI
b = O(60); cap('VI', 'A lei', b)
O(61, "A briga no Congresso foi feroz. O deputado Barbosa Lima apresentou mais de trinta emendas para atrasar a votação. E, no Senado, um dos discursos mais inflamados contra a vacina foi feito justamente por Barata Ribeiro, o mesmo prefeito que, onze anos antes, tinha derrubado o Cabeça de Porco.")
O(62); O(63); O(64)
O(65, "Muita gente aprendeu que a obrigatoriedade foi uma invenção de Oswaldo Cruz. Não foi. O Brasil tinha leis de vacinação obrigatória desde os tempos do Império. Só que ninguém as cumpria, e ninguém as fiscalizava. Desta vez, o governo estava disposto a fiscalizar.")
O(66); O(67); O(68); O(69)

# ============================================================ VII — SEIS DIAS
b = O(70); cap('VII', 'Seis dias', b)
O(71); O(72); O(73); O(74); O(75); O(76); O(77); O(78); O(79); O(80); O(81); O(82)

# ============================================================ VIII — A ESCOLA MILITAR
b = O(83); cap('VIII', 'A Escola Militar', b)
O(84, "Eram cerca de trezentos alunos. O general Silvestre Travassos depôs o comandante da escola, assumiu o controle e, ao lado do senador Lauro Sodré, preparou a marcha.")
O(85, "Já perto da meia-noite, os cadetes saíram armados em direção ao Palácio do Catete.")
O(86, "Na mesma hora, na Escola Militar de Realengo, outra tentativa de levante foi contida antes de começar pelo comandante da escola, o general Hermes da Fonseca. Guarde esse nome também.")
O(87); O(88); O(89)
O(90, "De manhã, a Escola Militar foi cercada e fechada. Os cursos acabaram transferidos para Realengo, longe do palácio, e ela nunca mais voltaria a funcionar na Praia Vermelha.")
O(91, "Com os militares derrotados, a vacina, que tinha sido o estopim, já era quase um detalhe. Mas, no bairro da Saúde, ainda havia quem não tivesse desistido.")

# ============================================================ IX — PORTO ARTHUR
b = O(92, "O bairro da Saúde, perto do porto, de ruas estreitas e ladeiras, virou uma fortaleza. As barricadas eram feitas de bondes virados, carroças, sacos de areia e pedras arrancadas do calçamento."); cap('IX', 'Porto Arthur', b)
O(93, "No alto de uma delas, os revoltosos exibiam uma peça de artilharia que assustava a polícia. Afinal, que canhão era aquele? Quando as tropas finalmente chegaram perto, descobriram: era um poste de iluminação deitado sobre um carrinho de mão, apontado como um canhão.")
O(94)
O(95, "E Prata Preta? No dia dezessete de novembro, às nove da manhã, ele foi preso. Seu nome verdadeiro era Horácio José da Silva, estivador e capoeirista. Quando o pegaram, fora das trincheiras, ele carregava dois revólveres, uma faca e uma navalha.")
O(96, "Com a queda de Porto Arthur, a revolta chegou ao fim. A punição estava só começando.")

# ============================================================ X — 461
b = O(97); cap('X', '461', b)
O(98); O(99); O(100); O(101)
O(102, "E como quatrocentas e sessenta e uma pessoas foram parar no Acre? Foram colocadas em navios e mandadas para lá, a milhares de quilômetros, na fronteira da Amazônia.")
O(103)
O(105, "Prata Preta estava entre os mandados para o Acre. Do que aconteceu com ele depois, quase nada se sabe.")
O(104, "Já os cadetes da Escola Militar, e o próprio Lauro Sodré, acabaram anistiados pouco tempo depois.")
NV("A história de como o Acre virou brasileiro, aliás, comprado da Bolívia um ano antes, também dava um vídeo inteiro. Se você quer esse, escreve Acre nos comentários.", [PL(102, 1)])
NV("Quatro anos depois, a cidade ia ter outra chance de escolher.", [PL(106, 0)])

# ============================================================ XI — 1908
b = O(106, "Mil novecentos e oito. E o que aconteceu quando a varíola voltou? Uma nova epidemia atingiu o Rio de Janeiro, e a estatística oficial registrou mais de nove mil mortes na capital."); cap('XI', '1908', b)
O(107)
O(108); O(109)
O(111, "Então, a revolta foi mesmo só por causa de uma agulha? Para os moradores dos cortiços, a vacina chegou junto com o despejo, o aluguel caro, a multa e a polícia na porta. Não é difícil entender por que, para muitos deles, ela parecia mais uma agressão do que um remédio.")
O(112)

# ============================================================ XII — O QUE FICOU (hoje)
b = NV("Hoje, quem anda pelo centro do Rio ainda passa por cima dessa história. A Avenida Central virou Avenida Rio Branco em mil novecentos e doze. E, na ponta dela, o Theatro Municipal, inaugurado em mil novecentos e nove, continua de pé.",
       [pl([AV(140, ceu='claro'), C(n=10, x0=100, x1=1800, y=980, h=160, semente=141, anda=True, mulheres=.5)], cam=cam(1, 1.05, (900, 540), (1020, 540)),
           local=dict(titulo='Avenida Rio Branco', sub='Rio de Janeiro, hoje'))])
cap('XII', 'O que ficou', b)
NV("Em Manguinhos, o pequeno laboratório de Oswaldo Cruz virou a Fundação Oswaldo Cruz, a Fiocruz. O castelo mourisco que ele mandou construir lá ainda é a sede.",
   [pl([F('cidade', semente=142, casas=False, sol=[1500, 230, 54]), T('casteloMourisco', x=960, y=900, esc=1.1), C(n=5, x0=300, x1=1600, y=990, h=150, semente=143, anda=True, mulheres=.5)],
       cam=cam(1.0, 1.06, (960, 560), (960, 520)), local=dict(titulo='Fiocruz', sub='Manguinhos, Rio de Janeiro'))])
NV("O Morro da Favella, onde se instalaram os soldados de Canudos e muita gente expulsa dos cortiços, hoje se chama Morro da Providência. É considerado a primeira favela do Brasil, e deu nome a todas as outras.",
   [PL(112, 1)])
NV("E aquele general que segurou o levante em Realengo, Hermes da Fonseca? Em mil novecentos e dez, ele virou presidente da República.",
   [pl([F('interior', parede='#D8CCB2'), T('quadro', x=760, y=300, w=400, h=300), P(x=1300, y=1150, h=760, dir=-1, paleto='#2F3D55', camisa='#F0ECE4', calca='#2F3D55', bigode=True, cabelo='#2A1E18', braco='costas', pele='#D6A57C')],
       cam=cam(1, 1.04), placa=dict(nome='Hermes da Fonseca', funcao='Presidente, 1910 a 1914', lado='esq'))])
NV("Barata Ribeiro, o prefeito do Cabeça de Porco, virou nome de uma das ruas mais movimentadas de Copacabana. E Prata Preta, o homem da barricada, dá nome, desde dois mil e quatro, cem anos depois da revolta, a um bloco de carnaval que desfila pelas ladeiras da Gamboa e da Saúde.",
   [PL(81, 0)])
O(113, "Mais de cem anos depois, a pergunta continua no ar: como convencer uma população inteira a confiar na ciência, quando ela não confia em quem governa?")

# ============================================================ FECHO ESPELHADO
NV("Rio de Janeiro, novembro de mil novecentos e quatro. Lampiões quebrados, bondes em chamas, uma cidade inteira no escuro por causa de uma vacina.",
   [PL(2, 1)])
NV("A revolta durou seis dias. A varíola, quase mais setenta anos no país. E, no fim, quem venceu foi a vacina. Essa foi a história da Revolta da Vacina, do lampião quebrado à fila da vacina.",
   [PL(107, 0)])
# ============================================================ PEDIDOS
NV("Se você chegou até aqui, deixa o seu like e se inscreve no Curva de Nível. Se alguém da sua família morava no Rio naquela época, ou se você mora hoje na Saúde, na Gamboa ou na Providência, conta pra gente nos comentários. E comenta qual história você quer ver contada do começo ao fim. A próxima já está a caminho.",
   [PL(110, 0), PL(113, 0)])

ns['cortes'](N)
saida = os.path.join(AQUI, 'blocos-revolta-v2.json')
json.dump(dict(titulo='A Revolta da Vacina', canal='Curva de Nível', blocos=N), open(saida, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
pal = sum(len(b['texto'].split()) for b in N)
print(len(N), 'blocos', sum(len(b['planos']) for b in N), 'planos', pal, 'palavras', f'~{pal/155:.1f} min com a voz Adam')
