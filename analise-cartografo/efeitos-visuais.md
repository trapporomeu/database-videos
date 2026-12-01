# Efeitos visuais — luz, água, fogo, fumaça, chuva, brilho, tempo passando
Segunda rodada da análise: busca de **efeitos** nos 4 vídeos (navio afundando, fogo, chuva, apagão, flash, etc.).
Como foi feito:
- varredura automática de mudanças de luz dentro do plano (139 eventos; a maioria era entrada/saída de cartão de capítulo);
- folhas de 8 quadros para 54 trechos candidatos;
- 30 fps (quadro a quadro) nos efeitos que valiam a pena, com curva de luz/cor por quadro (`ferramentas/serie.py`) e
  velocidade por fluxo óptico (`ferramentas/fluxo.py`).

Tempos em min:s do vídeo. Pixels sempre na escala 1920x1080. "Quadro" = 1/30 s.
Só números e descrições; nenhuma imagem dos vídeos vai para o repositório.

---

## 1. Luz

### 1.1 Flash de máquina fotográfica (SP 20:09.7 e 20:12.2 — "PRETO E BRANCO", fotos que rodaram o mundo)
- **Subida.** Salto em **1 quadro**: luz média 128 → 214, quase tudo branco (76 % dos pixels acima de 200).
- **Queda.** Desce **linear**, ~10 pontos por quadro, em **9 quadros (0,3 s)**. Para um pouco abaixo do normal: a imagem
  fica dessaturada.
- **Volta da cor.** A cor volta com desaceleração em **~0,6 s**.
- **A foto.** Junto com o flash, a foto em P&B (com borda branca) aparece no canto e cresce. Cada flash "tira" uma foto.
- **Repetição.** Dois flashes a 2,5 s de distância.
- **Receita.** Retângulo branco por cima de tudo: opacidade 0,85 no quadro 0, linear até 0 em 0,3 s. Saturação da cena
  em 0,6 → 1 em 0,6 s.

### 1.2 Clarão branco (GP 30:14.4 — espada caindo no rio)
- **Subida.** +100 de luz em 1 quadro.
- **Pico.** Fica **3 quadros** no máximo.
- **Queda.** Desce **linear em 13 quadros (0,43 s)**.
- **Uso.** Marca o instante do gesto simbólico, não uma explosão. Não tem som visual de impacto: só o branco que cobre
  a cena e some.

### 1.3 Dias passando em segundos (CE 20:36.9 — tonéis amarelos no depósito)
- **O que acontece.** O céu e a cena **ciclam dia → noite → dia duas vezes** dentro do mesmo plano, depois assentam no
  dia. Céu (faixa de cima): 159 → 38 → 194 → 38 → 192.
- **Ritmo.** Cada ciclo leva **~26 quadros (0,87 s)**, em curva de seno (entra e sai devagar).
- **Movimento.** Câmera parada. O caminhão anda; a noite tem estrelas.
- **Uso.** "Passaram-se dias/meses" sem texto.

### 1.4 Entardecer dentro do plano (SP 21:31 — ponte com multidão e trem)
- **Etapas, no mesmo plano:**
  1. dia azul parado 0,4 s;
  2. **queda linear** da luz do céu (195 → 105) em **0,9 s**, passando por **laranja/rosa** (pôr do sol);
  3. patamar de **0,33 s** no laranja;
  4. **queda linear** 105 → 38 em **1,1 s** até azul-escuro de noite.
- **Postes.** Acendem durante a parte cinza-azulada; cada poste tem um ponto de luz com halo pequeno.
- **Trem.** Entra pela direita durante a transição.
- Total **~2,4 s** de dia a noite.

### 1.5 Luz do cômodo apagando + brilho azul nascendo (CE 18:27 — sala com o pó de césio no chão)
- **Luz do dia.** O feixe de sol da janela no chão some, e a luz do piso cai 107 → 83 em **1,0 s** (quase linear,
  freando no fim).
- **Brilho azul.** Enquanto escurece, nasce no chão um **ponto azul-ciano com halo radial** que ilumina a parede atrás.
  Atinge o máximo em ~0,6 s.
- **Depois.** Uma pessoa entra pela porta (só as pernas) e passa.
- É o "apagão" do canal: **não existe apagão de cidade** nos 4 vídeos. Quando a luz apaga, é para revelar um brilho.

### 1.6 Céu escurecendo com nuvens + relâmpago difuso (FO 22:10 — a praga chegando ao seringal)
- **Nuvens.** Nuvens escuras (elipses sobrepostas em 3–4 tons de cinza) cobrem o céu.
- **Escurecimento.** A luz da metade de cima cai **202 → 67 em ~2,1 s**: rápido no início, freando no fim.
- **Relâmpago.** Não é raio desenhado: **o fundo das nuvens se acende por trás** (mancha clara difusa embaixo à direita).
  - Sobe em **3 quadros** (+35 de luz).
  - Cai em ~3 quadros.
  - Segunda piscada menor 2 quadros depois.
- **Saída.** Logo em seguida a cena mergulha no preto (~0,8 s) e corta.

### 1.7 Luz vermelha pulsando (SP 21:42.6 — garimpeiros na ponte à noite, "ETEVALDO ARANTES")
- **Forma.** Anéis concêntricos vermelhos (halo de sirene) atrás das silhuetas, um de cada lado.
- **Pulso.** A cada **45 quadros (1,5 s)**: sobe em 1 quadro e cai em ~6 quadros.
- **Respiração.** Entre pulsos, os dois lados "respiram" devagar **em oposição** (um cresce enquanto o outro diminui),
  como giroflex.

### 1.8 Vela e chama pequena
- **Vela na mesa (GP 20:31 e 23:28 — carta de Caxias, sala escura).** Halo amarelo radial grande em volta da chama, com
  oscilação mínima (~3,5 Hz, quase imperceptível). Ilumina mesa e personagem.
- **Cemitério (CE 1:08).** Dezenas de velinhas como pontos amarelos com brilho, piscando devagar em tempos diferentes.
  Há névoa por cima.
- **Retrato (CE 0:34).** O halo atrás do retrato oval da menina **ilumina o fundo escuro**, como foco de luz.

### 1.9 O que NÃO é efeito
Das 139 quedas de luz achadas na varredura, quase todas são o **mergulho no preto dos capítulos**
(ver `micromovimentos.md` §7). Ex.: CE 10:09.6, 12:43.9, 25:58.6, GP 9:40.9. A cena escurece em ~0,45 s, entra o
cartão do capítulo sobre fundo escurecido, e clareia em ~0,3 s.

---

## 2. Água

### 2.1 Navio afundando (GP 14:31–14:37 — vapor brasileiro no Riachuelo)
- **Navio.** Inclinado **~10°** (proa para baixo, à direita). A linha d'água sobe pelo casco **devagar e linear**: em
  **6 s** afunda cerca de uma altura de casco, até sobrar só o convés.
- **Por cima.** Fogo laranja pequeno no convés (mudando a cada quadro) e **bolas de fumaça preta** saindo da chaminé, que
  sobem e somem.
- **Água.** Uma mancha escura (sombra/óleo) sob o navio vai sumindo. Sem espirro, sem ondas.
- **Câmera.** Acompanha de leve, subindo e aproximando.
- **Texto.** A placa "11 DE JUNHO / DATA MAGNA DA MARINHA DO BRASIL" entra 4,5 s depois do início (fade).
- **Céu.** Lilás de entardecer.

### 2.2 Respingo de algo caindo na água (SP 21:40.8 — rio escuro sob a ponte, noite)
- **Pico.** Um **pico branco em forma de cone** sobe da água em **2 quadros**, chega à altura máxima em ~0,2 s, com
  **duas gotinhas** dos lados. Desce e some em **0,53 s**.
- **Anéis.** Ao mesmo tempo **3 anéis elípticos achatados** (perspectiva) abrem na horizontal e ficam ~1 s.
- **Luz.** Durante o respingo o fundo pisca levemente de tom, quadro sim, quadro não.
- **Leitura.** É pequeno e silencioso: o efeito conta "um corpo caiu" sem mostrar.

### 2.3 Espuma do hidroavião pousando (FO 15:12.7)
- **Espuma.** Manchas brancas irregulares ao longo do casco, **redesenhadas a cada quadro**, mais altas na frente.
- **Avião.** Desliza e se inclina um pouco; a espuma diminui conforme ele freia.
- **Fundo.** Cidade em camada separada, quase parada.

### 2.4 Objetos boiando (SP 21:59 — chapéus e sacolas no rio ao entardecer)
- **Objetos.** Chapéus amarelos/brancos e objetos espalhados na água, balançando sobre o lugar.
- **Câmera.** Corre devagar para a direita.
- **Corte.** Corta para água lisa com a placa "2 → 9 / MORTOS, PELO NÚMERO OFICIAL": a contagem muda.
- **Leitura.** Morte mostrada por ausência (só os chapéus).

### 2.5 Debaixo d'água (SP 24:02.5 ouro no fundo; SP 24:47.5 "MERCÚRIO NO FUNDO")
- **Mergulho.** A câmera **desce da superfície** para dentro da água:
  - verde em degradê, mais escuro com a profundidade;
  - **raios de luz diagonais** (~60°), faixas mais claras semitransparentes que se deslocam devagar;
  - a parede em degraus da cava aparece à esquerda.
- **Ouro no fundo.**
  - O tesouro tem **anéis concêntricos amarelos** de brilho em volta e uma **cintilação em estrela** que pisca.
  - A pergunta "AFINAL, AINDA TEM OURO LÁ EMBAIXO?" monta palavra por palavra antes do mergulho.

### 2.6 Gota e líquido escorrendo (FO 0:54 e 1:04 — látex da seringueira)
- **Escorrendo.** Uma linha branca **desce pelo corte em espiral** do tronco. Na ponta, **gotas se formam e caem** a
  cada ~0,5 s na tigela, e o nível branco da tigela sobe.
- **Close de gota.** Uma gota branca grande parada no centro, com **bokeh** (círculos verdes grandes desfocados) no
  fundo. A gota balança de leve; os círculos derivam.

### 2.7 Bateia com mercúrio (SP 19:41.5)
- **Bateia.** Vista de cima/frente, com o líquido cinza e **pontinhos dourados que cintilam** e giram devagar com a água.

---

## 3. Fogo e fumaça

### 3.1 Fumaça em bolas (GP 0:21 e 31:18 ruínas de Assunção; SP 19:21 tendas; GP 14:31 chaminé)
- **Desenho.** **Círculos cinza semitransparentes**, sem contorno. Onde se sobrepõem fica mais escuro.
- **Movimento:**
  - sobem a **~100–120 px/s** (medido: 98 px/s GP, 122 px/s SP);
  - deriva lateral pequena (~8 px/s, sempre para o mesmo lado);
  - **crescem 3–4x** de diâmetro enquanto sobem;
  - ficam **mais claros e transparentes** no alto até sumir.
- **Colunas.** Várias colunas por cena, **defasadas** (cada uma solta bolas no seu tempo). Algumas bolas passam **na
  frente** dos prédios, não só atrás.
- **Cor.** Fumaça de incêndio = cinza-escuro / quase preto. Vapor (usina CE 23:00.5) = branco, bolas maiores e mais
  lentas.

### 3.2 Coluna de fumaça preta atrás da mata (FO 14:03)
- **Coluna.** Escura, desfocada, cresce por trás das árvores enquanto a multidão está na frente.
- **Leitura.** Anuncia o motim antes de mostrar o fogo.

### 3.3 Noite com tochas e fogueira (FO 14:05 — "O BRASIL PARA OS BRASILEIROS…")
- **Multidão.** Em **silhueta preta** contra a casa iluminada, com **tochas** (pontinhos laranja com halo) acima das
  cabeças.
- **Fogueira.** No chão, línguas laranja/amarelo mudando a cada quadro; janelas da casa acesas.
- **Texto.** Papel de citação com o canto entra por cima.

### 3.4 Horizonte em chamas à noite (FO 14:16.7)
- **Cena.** Rio escuro com lua.
- **Horizonte.** Na linha do horizonte, uma **mancha laranja-avermelhada difusa** (cidade queimando) com fumaça subindo.
- **Barco.** Um barco com janelas acesas passa na frente. O fogo de longe é só cor e brilho, sem chamas desenhadas.

### 3.5 Fogo dentro de objeto (SP 15:33.5 forno derretendo ouro; CE 22:40.5 TV)
- **Forno.** De tijolos com boca laranja brilhante: chamas animadas e o ouro mudando de cor ao entrar.
- **TV.** Mostra imagem de fogo/explosão (Chernobyl) enquanto a família assiste, parada. O efeito está **dentro da
  tela**, pequeno.

### 3.6 Fogo e chuva já medidos antes
Ver `micromovimentos.md`:
- §6.1 fogo da floresta, línguas independentes;
- §6.2 chuva no acampamento;
- §6.5 fumaça da fogueira;
- §6.6 batalha naval e fumaça de canhão rente à água.

---

## 4. Chuva e tempo ruim

### 4.1 Chuva sobre o rio (GP 18:20 — Curupaiti)
- **Riscos.** Brancos finos (~2 px de largura × ~30 px de comprimento), inclinados ~10–15°, opacidade ~0,6.
- **Densidade.** **~140 riscos por quadro** na tela cheia.
- **Animação.** **Posições totalmente novas a cada quadro**: não dá para seguir um risco de um quadro ao outro.
  É chuva "piscada", não chuva que cai.
- **Cena.** Céu cinza chapado, nuvens claras, fumaça escura dos navios. No corte seguinte, os encouraçados com colunas
  grossas de fumaça preta.

### 4.2 Chuva na frente dos personagens (CE 19:36 — equipe de capa amarela demolindo)
- **Riscos.** Iguais (mais longos e um pouco menos densos), **por cima dos personagens**.
- **Chão.** Poças no chão com reflexo.
- **Transição.** A chuva entra junto com uma fusão rápida do plano seco para o molhado: mesma cena, outro momento.

---

## 5. Brilho / radiação (o "efeito assinatura" do vídeo do Césio)

### 5.1 Ponto azul que ilumina o ambiente (CE 1:48, 3:13, 7:33.9, 18:27)
- **Desenho.** Núcleo **branco-ciano** pequeno, **halo radial azul** grande (degradê até transparente), e **luz
  projetada** no chão e nas paredes próximas.
- **Nascer (CE 1:48, ferro-velho à noite).** A área azul cresce de 1,4 % para **21 % da região em ~1 s**, em curva de
  seno, e continua crescendo devagar. Ou seja, o brilho "acende" e depois espalha.
- **Faísca (CE 7:33.9, chave de fenda na cápsula).** Pontinhos brancos saltam do ponto de contato, a cada poucos quadros.

### 5.2 Pontos brilhantes se acumulando (CE 8:12 — carro "todo enfeitado, cheio de cores" à noite)
- **Pontos.** Pontinhos coloridos com brilho **aparecem aos poucos** sobre o carro ao longo de ~4 s. A contagem de
  pixels claros sobe 0 → 0,9 %, acelerando no fim.
- **Saída.** O papel com a citação sai em fade e a câmera fica no carro todo pontilhado.

### 5.3 Objeto flutuando (CE 3:15.5 — cubo de sal)
- **Fundo.** Escuro com partículas brancas.
- **Cubo.** Branco girando devagar no centro, flutuando em microssubidas.

### 5.4 Marcações aparecendo sobre o mapa/cidade (CE 18:55.9)
- **Mapa.** Vista de cima das casas com "85 CASAS / 7 DERRUBADAS".
- **Marcas.** **X amarelos** aparecem um a um sobre as casas atingidas. Antes, num mapa-papel, círculos laranja
  marcavam os focos.

---

## 6. Ondas e sinais

### 6.1 Anéis de som (FO 7:49 — apito da caixa d'água, "11 km / O ALCANCE DO APITO")
- **Anéis.** **Brancos finos semitransparentes** saindo do apito: um novo a cada **~0,3–0,4 s**. Crescem sem parar e
  ficam mais transparentes ao crescer; **~3 visíveis** ao mesmo tempo.
- **Vapor.** Uma baforada branca sobe do apito no começo.
- **Etiqueta.** "11 km" fica parada no canto. A câmera recua devagar mostrando a extensão.

### 6.2 Anéis de luz
- Vermelhos da sirene (1.7) e amarelos do ouro (2.5) usam o mesmo desenho: **anéis concêntricos com degradê**.

---

## 7. Tempo e máquinas

- **Relógio acelerando (FO 0:26.5).**
  - Começa normal: ponteiro de segundos andando.
  - Depois de ~0,3 s **acelera** (entra devagar e vai ganhando velocidade): ao fim de 1,2 s o ponteiro de minutos já dá
    ~meia volta a cada 0,1 s, e o das horas anda junto.
  - Fundo de madeira listrado.
  - "O tempo passou" sem texto.
- **Máquina de escrever (FO 16:54).**
  - A folha **sobe saindo do rolo** já escrita e **voa para cima**; folhas soltas e lápis na mesa.
  - Depois corte para o mapa de plantio "LONGE DO TRABALHO".
- **Balão inflando (GP 21:15).**
  - O envelope do balão no chão **cresce de elipse achatada até esfera** em ~3,5 s, freando no fim, com os gomos
    desenhados.
  - Soldados em volta parados (só respiração).
  - No plano seguinte, a vista de dentro do cesto (GP 21:34) com o rio serpenteando embaixo e baforadas brancas
    subindo.
- **Guindaste (CE 0:36.5).** Desce o caixão, devagar e constante, enquanto o título "UMA MENINA NUM CAIXÃO" monta
  palavra por palavra.

---

## 8. Padrões gerais dos efeitos
1. **Todo efeito é chapado e simples**: círculos, riscos, degradês radiais, elipses. Nada de partículas realistas. O que
   dá vida é o **tempo**: troca a cada quadro (fogo, chuva, espuma) ou curvas bem medidas (flash, ciclo, entardecer).
2. **Três velocidades:**
   - **instantâneo** (flash, clarão, relâmpago: 1–3 quadros para subir);
   - **rápido** (queda de flash 0,3–0,45 s; ciclo de dia 0,87 s);
   - **lento** (navio afundando 6 s; escurecer 2 s; balão 3,5 s).
3. **Luz é o efeito mais usado**: halos radiais (vela, brilho azul, sirene, ouro, poste) aparecem nos 4 vídeos. Todo
   ponto de luz tem halo.
4. **Mudança de hora dentro do plano** em vez de corte: entardecer, ciclo dia/noite, luz apagando.
5. **Efeito sempre ligado à narração**:
   - flash = fotos famosas;
   - respingo = corpo jogado no rio;
   - chapéus boiando = mortos;
   - anéis = alcance do apito.
   Nunca é enfeite solto.
6. **Morte e destruição por sugestão**: chapéus, respingo, ruínas com fumaça, caixão no guindaste. Nunca sangue.
7. Os efeitos ficam **num plano só** e quase sempre com **câmera lenta ou parada**, para o olho ler.

---

## 9. Lampião (5º vídeo, 01/12/2026) — efeitos novos medidos

### 9.1 Casas pegando fogo uma a uma (LA 9:56–10:04, Nazaré)
- **Fogo.** Num plano largo do povoado, as casas **pegam fogo em sequência, da esquerda para a direita**: uma nova a
  cada ~0,5 s. Em ~3 s a fileira inteira queima.
- **Fumaça.** Cada casa ganha sua **coluna de fumaça preta** desfocada, que cresce para cima.
- **Céu.** Vai de azul para cinza-alaranjado durante o incêndio.
- As chamas seguem o padrão do §6.1: línguas que trocam de forma a cada quadro.

### 9.2 Calendário que pula anos (LA 7:02, 1921 → 1932)
- **Folhas.** Arrancam-se sozinhas em ritmo constante de **~4,5 anos por segundo** (um ano a cada 0,2 s). Cada folha
  gira e cai para baixo e para a direita, e o bloco treme a cada arrancada.
- **Uso.** Em 1,5 s depois do último ano a cena corta. Usado também para 1960 → 1969 e na abertura (1958).
- **Variante.** Calendário de mês com **dias riscados em X vermelho** um a um (prazo de 30 dias).

### 9.3 Balões de fala com "?" (LA 6:31, a lamparina e o apelido)
- **Balões.** Lamparina acesa no chão à noite, com halo amarelo. Aos 0,6 s entram **3 balões brancos**, um depois do
  outro (~0,1 s entre eles), crescendo de pequeno para o tamanho cheio em ~0,2 s.
- **"?".** ~1,6 s depois, um **"?" vermelho é desenhado como traço** em cada balão (~0,3 s cada), também em sequência.

### 9.4 Teia que se monta (LA 18:15, "CANGAÇO S.A.", 38 s num plano só)
1. Fundo bege de papel com vinheta. **Só o chapéu de Lampião** no centro por 4 s.
2. **Fios radiais** saem do chapéu (~1 s) e depois **fios em círculo** fecham a teia.
3. Nas pontas aparecem pessoas: em cima, **silhuetas pretas dos poderosos** (coronel, padre, juiz, deputado, palácio do
   governo); embaixo, **gente colorida** (vaqueiros, comerciantes, mulheres). Chamada "UMA REDE DE GENTE".
4. A câmera **aproxima o nível de cima**: cada silhueta ganha um **halo dourado**, uma de cada vez, junto com a fala
   que as nomeia.
5. Afasta. Corte para um **prédio desenhado só a traço** que **ganha cor** (contorno → preenchido), com chamada
   "CANGAÇO S.A.".
6. Volta à teia, agora aproximando o **nível de baixo** ("a tropa invisível").
7. A mesma teia reaparece no cap. VI **perdendo fios** quando a polícia passa a contratar sertanejos.

### 9.5 Filme dentro do vídeo (LA 0:32, 20:48, 21:50, 22:57, 23:05–23:13)
- **Rolo de fotogramas** atravessando a tela na horizontal, com luz de projetor atrás (halo branco).
- **Fotograma P&B:** a cena do vídeo dessaturada por inteiro, com **faixas pretas de perfurações** nos dois lados e
  um fotograma passando para o seguinte. A animação continua dentro (vapor da chaleira).
- **Cinema:** tela clara e plateia em silhueta.
- Prateleira de **latas de filme**; mãos de luva segurando fotogramas ("SOBRARAM 15 MINUTOS").
- **Visão pela lente** da câmera: um círculo escuro com a cena pequena no centro.

### 9.6 Lembrança e sépia (LA 19:18 e 32:13)
- **Lembrança.** Quando uma moradora conta o que a mãe viveu, as cenas da volante e da casa aparecem **em tons
  apagados** (bege-acinzentado, contorno visível). É um passado dentro do passado.
- **Sépia.** No pedido de comentário, a cena do avô contando história **corta para a mesma cena em sépia**. A saturação
  cai de 120 para 52 num corte seco e depois de 52 para 46 num segundo passo, sem fade.

### 9.7 Fusão longa do fecho (LA 32:46)
- **A única fusão de verdade dos 5 vídeos.** A rua de Juazeiro (1926, multidão e Lampião a cavalo) se **dissolve**
  no rio de Angico à noite (1938, canoas da volante).
- **Medida.** **1,0 s (31 quadros), linear**: a diferença por quadro fica constante em ~3,5 e a luz cai de 135 para 67.
- **Uso.** Guardada para ligar o primeiro e o último lugar da história. Nunca é usada como transição comum.

### 9.8 Caixa de comentário (LA 32:13)
- **Desenho.** Pílula escura arredondada no alto à esquerda, com **ícone de balão de comentário amarelo** e texto
  branco "Alguém da sua família tem uma história do tempo de Lampião?".
- **Entrada.** Aparece **3 quadros depois do corte**, já inteira, sem animação de entrada. Fica parada enquanto a
  câmera se mexe levemente.
- É a versão visual do pedido de comentário, que nos outros vídeos era só falado.

### 9.9 Objeto no lugar da pessoa
- **Chapéus:** 11 na escadaria da prefeitura (as cabeças); espalhados pela grota (os mortos); diminuindo num fundo
  bege para contar o bando que encolhe.
- **Duas canecas:** uma cheia e uma vazia com o bule, para "como foi o tiro?".
- **Coração partido + saco + documento com "?":** as hipóteses do assassinato de Abrahão.
