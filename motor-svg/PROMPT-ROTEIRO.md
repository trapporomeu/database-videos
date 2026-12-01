# Prompt: narração → planos (`blocos-<tema>.json`) — motor SVG v9

Cole no Claude (ou no Claude Code dentro desta pasta) junto com a narração. Para 25–30 min, faça **capítulo por capítulo**
(25–40 planos cada). Leia antes `gerar_revolta_longa.py` (exemplo completo de 27 min), `catalogo.html` (todas as peças animadas)
e o `banco/biblioteca-svg.json` do repositório.

---

## 0. Vida e variedade — o que deixa o vídeo gostoso de assistir (medido; vale mais que todo o resto)
Comparação por código entre os 4 vídeos da referência e o nosso v2 da Revolta (`analise/vida.py`, `analise/RELATORIO.md`):
| | referência | nosso v2 |
|---|---|---|
| área da tela que se mexe em 4 s (mediana, MP4) | 7–13 % | 2,2 % |
| trechos de 4 s parados | 4–8 % | 38 % |
| quadros com um "quase-gêmeo" a mais de 1 min (repetição) | 5–14 % | 27 % |
| cenas visualmente distintas por minuto | 18–22 | 9,6 |
| cenário mais usado | — | `cidade` em 31 % dos planos |
| planos sem ninguém andando, falando ou trabalhando | quase nenhum | 69 % |

O que a referência faz e nós não fazíamos — **regras**:
1. **Toda cena tem um VERBO visível.** Antes de escrever o plano, diga o que está acontecendo nele: alguém cava, carrega, serve,
   bate na porta, despeja, escreve, corre; um veículo passa; fumaça sobe; uma rota se desenha; um número cai. Gente só parada
   em pé olhando para a câmera não é cena. Nenhum trecho de mais de ~3 s sem nada se mexendo.
2. **Encha a cena de gente fazendo coisas diferentes.** A referência põe dezenas (às vezes centenas) de pessoas pequenas, cada uma
   numa atividade: fila andando, gente comendo, conversando, carregando sacos, crianças correndo. Multidão parada em linha não serve.
   O motor já dá vida a quem está parado na `multidao` (respira, vira, conversa, gesticula; ~12 % passa andando — `passantes`
   ajusta, `vida:0` desliga para tropa em forma); mas a AÇÃO principal você escreve.
3. **Cubra a situação como um filme**: a mesma cena em 2–4 planos de distâncias diferentes — geral (quem, onde) → médio (a ação) →
   close (o rosto, a reação, o objeto) → de volta ao geral ou outro ângulo. A ação continua de um plano para o outro.
   ~25 % médios (`h` 450–750) e ~10–15 % closes (`h` 900–1500, rosto com `expressao`, `fala`, `gesto`).
4. **Números viram objetos que se transformam na tela**: pilha de dinheiro que cresce ao lado de uma pilha de ouro minúscula,
   ícones que somem enquanto um contador cai (`pictograma`), barras que crescem (`barras`), fila que encolhe, mapa com rota que
   se desenha. Uma dessas a cada ~2 min.
5. **Não repita cenário nem composição.** O mesmo cenário em no máximo ~20 % dos planos; mude lugar, hora do dia, interior ×
   exterior, ângulo e distância. Use `semente` diferente e peças sob medida. Mapas nunca parados (rota, marcador, mergulho).
6. **Detalhes que mexem** em cena aberta: fumaça, bandeira, pássaros, insetos (`enxame`), água (`jato`), bolhas (`bancadaLab`),
   portas que abrem (`porta` com `dentro`), névoa (`miasma`), rodas, cavalos.
7. **Confira antes de gravar**: `python analise/vida.py roteiro` (mede cada plano com a câmera congelada). Metas: mediana
   **>= 2 %**, tempo parado **<= 10 %**, nenhum plano parado com mais de 5 s, cenário mais usado **<= 20 %**. Reescreva os
   planos que ele apontar. Exemplo completo das regras: `gerar_demo_mosquitos.py` (capítulo "O mata-mosquitos" reescrito:
   tempo parado de 66 % → 14 %, movimento ×3).

## 1. Ritmo, câmera e ângulo (medido na referência — ver `camera-efeitos-medidos.json`)
1. **Um plano a cada ~5–7 s** (mediana medida 4,8–5,7 s). 25–30 min ≈ 230–300 planos. Bloco longo (mais de ~19 palavras por plano)
   ganha mais um plano, de preferência um **corte de aproximação** da mesma cena (`cortes()` em `gerar_revolta_longa.py`).
2. **A câmera quase nunca para** (só ~7–14 % dos planos). Distribuição a seguir:
   - **~58 % zoom de aproximação lento**: `cam.z` de 1,00 → 1,06 (mediana) em ~5 s ≈ **1 %/s**; às vezes até 1,4.
   - **~20 % zoom de afastamento**: 1,07 → 1,00.
   - **Deriva lateral junto com o zoom**: o centro anda ~13 px/s (p75 35 px/s) — `c` muda 50–150 px no plano.
   - **Velocidade constante do começo ao fim** (sem acelerar nem frear): o motor já faz assim; não use `ease:"suave"`.
   - **Para onde o zoom mira**: o assunto, um pouco à direita e abaixo do centro (ponto fixo mediano x 58 %, y 57 %). Use
     `cam.alvo:[x,y]` (o ponto fica parado na tela) em vez de mirar o céu.
   - **~10 % travelling longo**: cenário panorâmico de 2–3 telas (`"largura":5760` no plano + `{"t":"panorama",...}`),
     câmera percorrendo 1.500–4.500 px (rua inteira, rio → acampamento). Personagens andando no mesmo sentido.
   - **~14 % zoom grande (mais de 30 %)**: mergulhos contínuos — mapa-múndi → país → cidade (3–4× em ~6 s, `alvo` no marcador,
     `centralizar:true`), cena aberta → detalhe (porto → ponte do navio). Um a cada 1–2 minutos.
   - Sem rotação, sem tremor (use `tremor` só em explosão, raro).
   - **Deriva automática (v9)**: plano sem pan ganha sozinho ~16 px/s de deriva lateral (sentido alterna), com zoom mínimo 1,07.
     Para travar a câmera (texto, documento, infográfico centralizado) use `"cam":{…,"fixa":true}`.
   - **Movimento que o olho percebe (v9.1)** — a mediana (zoom ~1 %/s, deriva ~13 px/s) sozinha parece câmera parada; o que se
     nota na referência são os movimentos GRANDES, distribuídos assim (mais ou menos 1 a cada 7 planos de cada tipo):
     ~14 % **mergulhos** (zoom > 30 %: mapa → cidade, cena → rosto, inseto, bueiro), ~11 % **travellings longos** (> 500 px na tela,
     zoom ~1,3 e o centro andando 400–500 px: rua, fila, camas, quintal), ~20 % **afastamentos** que revelam o lugar (z 1,3 → 1,05),
     closes com aproximação de 13–16 % no rosto (`alvo`), e o resto com pan/zoom de 25–60 px/s. Alterne: nunca 3 planos
     seguidos com o mesmo tipo de movimento. Pan pedido que não cabe no zoom agora faz o zoom subir o mínimo para caber
     (antes era cortado e a câmera parecia parada). Conferir: o capítulo-exemplo `gerar_demo_mosquitos.py` (lista `CAMS`).
3. **Ângulos** (estimado em 520 quadros):
   - **~75–80 % frontal, na altura dos olhos** (vista de lado, horizonte 40–55 %): é o padrão.
   - **~10–15 % de cima para baixo**: documento sobre a mesa, mãos escrevendo/assinando, mapa aberto, objetos, navios vistos de
     cima — sempre com `vinheta` forte.
   - **~5 % elevado em três-quartos**: multidão em fileiras que diminuem com a distância (`plateia`), cava/garimpo, vale.
   - **~5 % por cima do ombro**: um personagem grande cortado na borda (`h` 900–1300, `x` perto de 0 ou 1920) e a cena ao fundo.
   - **raro**: corte transversal do terreno/subsolo; contra-plongée quase nunca.
4. **Enquadramento**: maioria ABERTA (pessoas `h` 90–190, muito céu e chão); médios (`h` 450–650) ~25 %; próximos (`h` 820–950) ~10 %.
5. **Mistura de cenas**: ~27 % do tempo em exteriores de dia (medido). Guia aproximado para o resto: ~20 % noite/entardecer ·
   ~20 % interiores · 10–15 % mapas e infográficos · o resto detalhes e documentos. Confira com `python analise/mistura.py`.
6. **Transição**: corte seco é o padrão. `"transicao":"mergulho"` (preto curto) na virada de assunto, ~1 a cada 6 planos.

## 2. Textos na tela (só estes)
| Campo | Onde fica | Quando usar |
|---|---|---|
| `cartao:{num,titulo}` (no bloco) | centro, numeral dourado + título | abre cada capítulo (9–15 capítulos em 25–33 min, ~2,4 min cada) |
| `local:{titulo,sub}` | canto inferior esquerdo, barra dourada | 1ª vez que a história chega a um lugar/data |
| `placa:{nome,funcao,lado}` | canto inferior | 1ª aparição de uma pessoa histórica, em plano médio/próximo |
| `papel:{sup,titulo}` | cartão creme no alto | datas e decisões importantes — no máx. 1 a cada 8 planos |
| **`chamada:{titulo,sub,de,ate}`** | **canto superior esquerdo** — palavra-chave branca e dourada, fio dourado curto, subtítulo pequeno | **0,4–0,7 por minuto depois da abertura** (média medida 0,42/min; ~15 em 27 min), 5–6 s cada, na virada de tema. `titulo` em 1–2 linhas separadas por `\|`, palavra dourada entre `<b>` `</b>`: `"O CANHÃO\|DE <b>MENTIRA</b>"` |
| **`pergunta:{texto,de,ritmo}`** | **centro superior**, aparece palavra por palavra | **só na abertura: 4–5 perguntas entre 0:25 e 1:00** (ganchos). Palavras-chave em `<b>` ficam douradas: `"UMA GUERRA POR CAUSA DE <b>UMA VACINA</b>?"` |

Não existe legenda corrida. A cartela do canal entra sozinha antes do capítulo I (montar.py).

## 3. Mapas com geografia real — Natural Earth (a mesma base da referência)
Contornos do **Natural Earth** (domínio público, naturalearthdata.com) em `geo-dados.js`: 242 países (ISO3), 27 estados (UF), 462 rios.
**Use `mapaRef`** (estilo da referência: mar azul-noite com vinheta, terra cinza-azulada clara com relevo suave, fronteiras brancas
finas, país em destaque laranja chapado com `destaques:{BRA:true}`); `mapaReal` continua para os estilos `claro` e `papel`.
Mapa regional às vezes usa cores pastel por país (`destaques` com várias cores). Nunca desenhe contornos à mão.
O relevo sombreado de verdade é um raster do Natural Earth ("Gray Earth with Shaded Relief"); o motor usa uma aproximação.
**Mergulho de mapa**: mundo → país → cidade num plano só: `"cam":{"z":[1,3.5],"c":[[960,540],[960,540]],"alvo":[x,y],"centralizar":true}`
onde `[x,y]` é a posição do marcador na tela (projete com a mesma `bbox`).
```json
{"t":"mapaReal","bbox":[-80,-35,-30,8],"estilo":"escuro",
 "destaques":{"BRA":"#D9A441"},"estados":{"AC":"#C9573A","RJ":"#C9573A"},"rios":5,"rotulos":["BRA","PER"],
 "rotas":[{"pts":[[-43.2,-22.9],[-35,-6],[-50,-0.5],[-67.8,-9.9]],"de":0.5,"ate":4,"tracejado":false}],
 "marcadores":[{"ll":[-43.2,-22.9],"texto":"RIO DE JANEIRO"},{"ll":[-67.8,-9.9],"texto":"ACRE","lado":"esq"}]}
```
- `bbox` = [lon mín, lat mín, lon máx, lat máx]; projeção Mercator ajustada ao quadro.
- `estilo`: `escuro` (mar azul-noite, terra cinza — o mais usado na referência), `claro`, `papel` (mapa antigo).
- `rotas` se desenham sozinhas entre os segundos `de` e `ate` do plano. Pontos em [lon, lat]; passe pelo mar quando a viagem for de navio.
- `rios`: número = nível de detalhe (0–9; 4–6 é bom), `false` desliga. `foco:[ISO3…]` deixa os outros países apagados.

## 4. Atuação dos personagens
- Andar medido: passo 0,63 s, pernas ±19°, **joelho dobra na fase de balanço** (automático em `anda:true`), cabeça sobe/desce 1,2 %.
  Correr: `anda:"correr"` (ciclo 0,62 s, pernas ±40°). Quem anda **sempre olha para onde vai** — o motor vira a pessoa pelo sinal de `vel`/`mv`.
- Rosto (`expressao`): susto, raiva, triste, grito, sorriso (padrão: neutro). Use em closes e nas thumbnails.
- Poses (`braco`): baixo, cruzado, segurar, apontar, erguido, cabeca, costas, picareta, pa, ombro (+`saco`), aperto, gesto,
  arremessar, discursar, mirar (fuzil), cartaz (+`texto`). `fala:true` mexe a cabeça. `cls:"balanco"` (respira) ou `"pular"` (protesto).
- **Conversa**: `{"t":"conversa","x":960,"y":990,"h":330,"a":{…pessoa},"b":{…pessoa}}` — duas pessoas sentadas a uma mesa de bar, falando e gesticulando.
- Peças de cena para sentar: `banco`, `mesaBar` (`copos:true`), `cadeira`, `sofa`.
- Multidão: `semente` diferente a cada plano; `uniforme:[paletó,calça,chapéu]` para tropas; `sinc:true` marcha; `braco:"mix"`.
  Vida automática (v9): quem está parado respira e troca o peso, ~18 % vira para o lado, ~30 % conversa, ~22 % gesticula,
  ~12 % passa andando (`passantes:0.25` para mais, `vida:0` para desligar). Pessoa avulsa parada respira sozinha.
  `cls` aceita várias animações separadas por espaço (`"respirar olhar"`).
- **Peças de ação (v9, `extensoes6.js`)**: `mosquito` {x,y,esc,raio} e `enxame` {x,y,n,raio,esc,voo} (voam em oito);
  `jato` {x,y,dx,dy,cor,larg,vel} (líquido escorrendo + respingo); `bancadaLab` {x,y,w} (frascos borbulhando);
  `pictograma` {cols,rows,gx,gy,y,de,ate,fim,cor,contador:{v0,v1,y,tam},anos:[[t,'1902'],…]} (ícones apagam e o número cai);
  `vassouraMarcha` {x,y,h,vel,tipo:'vassoura'|'seringa'} (caricatura); `telaMosquiteiro` {x,y,w,h}; `porta` {x,y,w,h,cor,de,
  dentro:{…peça}} (abre e mostra quem está dentro); `miasma` {x,y,n,larg,cor} (névoa rente ao chão); `rato` aceita `esc`.

## 5. Profundidade
- **Primeiro plano escuro nas bordas**: `{"t":"frente","tipo":"arbustos"|"folhas"|"poste"|"multidao","lado":"esq"|"dir"|"ambos"}`
  — use em ~1 a cada 6 planos abertos; ele se move mais que a câmera (paralaxe).
- **Camadas**: `{"t":"camada","prof":0.7,"el":[…]}` — `prof` < 1 = longe (move menos), > 1 = perto (move mais).
- **Câmera que acompanha**: `"cam":{"z":[1.1,1.1],"c":[[700,560],[700,560]],"seguir":60}` (px/s) para seguir quem anda.

## 5b. Efeitos visuais (como aparecem na referência)
| Efeito | Peça | Como usar |
|---|---|---|
| Chuva | `{"t":"chuva2","chao":960}` | riscos finos quase verticais em 3 camadas + respingos; já escurece e acinzenta a cena (`escuro`, `forca`). Céu `nublado`, `sol:false`. Câmera continua andando. |
| Fogo | `{"t":"fogo2","x":..,"y":..,"n":5,"largura":300}` (fileira sobre toras: telhado, barricada, navio) · `{"t":"fogo",...}` (foco pequeno) · `fogueira` | v9, medido (`fogo-medido.json`): línguas em folha com 3 cores chapadas (laranja à esquerda, âmbar, miolo creme), cada uma tremulando sozinha, toras na base, discos de brilho, brasas e fumaça. À noite o fogo fica aceso (não escurece com o `tom`). Nada de vermelho nem zigue-zague. |
| Explosão | `{"t":"explosao","x":..,"y":..,"de":0.5}` + `cam.tremor:8,tremorEm:0.6` | clarão, anel, bolas de fumaça que crescem e sobem, estilhaços. Raro. |
| Fumaça de canhão | `{"t":"fumacaCanhao","x":..,"y":..,"de":0.2,"per":1.6,"dir":1}` | bolas cinza-claras saindo da boca do cano (repete a cada `per`). |
| Fumaça de chaminé | `{"t":"fumaca",...}` | contínua, bolas cinza subindo. |
| Halo em anéis | `{"t":"halo","x":..,"y":..,"r":260,"cor":"#E8504A"}` | luz forte: lua, poste, brilho radioativo, incêndio. Faixas concêntricas. |
| Sirene | `{"t":"sirene","x":1500,"y":600}` | anéis vermelho e azul alternando ao fundo (polícia à noite). |
| Cone de luz | `{"t":"coneLuz","x":..,"y":..,"ang":0,"comp":560,"larg":360}` | poste, lanterna, holofote. |
| Vinheta forte | `{"t":"vinheta","forca":0.6}` | todo insert de documento, mãos, objetos em close. |

## 5c. Profundidade (mais)
- `{"t":"plateia","horizonte":560,"yLonge":720,"yPerto":1080,"hPerto":380,"fileiras":4,"n":8}`: multidão em perspectiva, fileiras menores ao fundo.
- Panorama: `"largura":5760` no plano + `{"t":"panorama","base":{"nome":"cidade","base":720},"partes":[{"semente":3},{"semente":5},{"semente":9}]}`
  (mesmo tipo de fundo nas partes; uma árvore esconde cada emenda).

## 6. Noites
`noite` (fundo) já escurece 22 % (`escuro` muda). Por cima, use **um** tom: `{"t":"tom","cor":"#101318","op":0.3}` (nunca passe de 0,35).
Ponha `lampioes:[…]` com `acesos:true` e janelas acesas para a cena não virar um borrão escuro. Entardecer: `ceu:"poente"` + tom `#2A2422` a 0,14.

## 7. Peças sob medida para cada vídeo (obrigatório)
Cada tema ganha um arquivo **`pecas-<tema>.js`** com os lugares, prédios, veículos e objetos que só existem naquela história
(ex.: `pecas-revolta.js` = Palácio do Catete, Escola Militar da Praia Vermelha, Avenida Central, Largo de São Francisco).
1. Liste na narração tudo que é **específico** (prédio famoso, máquina, navio, uniforme, paisagem) e procure 1–2 fotos/gravuras de época para tirar a silhueta.
2. Desenhe no mesmo estilo: formas chapadas, sem contorno preto, sombra = mesma cor 10–18 % mais escura, janelas verde-escuras ou azul-acinzentadas.
3. Registre com `ITENS.nome=e=>…` (objeto) ou `FUNDOS.nome=o=>…` (cenário) e inclua o arquivo em `index.html` antes de `motor.js`.
4. Veículos e animais: frente para +x (o motor espelha quando `vel` é negativo). Rode `analise/verifica_direcao.py`.
Peças genéricas novas da v7 (servem a qualquer tema): `predioEcletico` (mansarda, `cupula`), `igrejaBarroca`, `quiosque`,
`bondeBurro`, `tilburi` (`passageiro`), `barras` (gráfico de barras que cresce: `dados:[[rótulo,valor]…]`, `destaque`).
Peças v8: `chuva2`, `fogo2`, `explosao`, `fumacaCanhao`, `halo`, `sirene`, `coneLuz`, `vinheta`, `plateia`, `panorama`, `mapaRef`.

## 8. Formato
Cada bloco = `texto` (a fala) + `planos` (1–4, com peso `p`). O `montar.py` mede o áudio e divide o tempo pelos pesos.
```python
bloco("No dia dezessete de novembro, às nove da manhã, Prata Preta foi preso.",[
  pl([cidade(111,ceu='nublado',sol=False),C(n=3,x0=500,x1=900,y=1100,h=520,uniforme=SOL,fuzil=True),P(x=1250,y=1110,h=560,dir=-1,braco='costas',**PRETA)],
     cam=cam(1,1.04),placa=dict(nome='Horácio José da Silva',funcao='"Prata Preta"',lado='dir'),chamada=CH('O FIM DE|<b>PORTO ARTHUR</b>','17/11/1904'))])
```
Fatos: só datas, nomes e números que estiverem na narração (e que tenham fonte).

## Biblioteca completa
Abra `catalogo.html`. Resumo: pessoas e multidões; veículos (carro, jipe, caminhao, bicicleta, onibus, locomotiva, barco, vapor,
canoa, cavalo, aviao, bonde, bondeBurro, tilburi, carroca, navio); construções (casaMadeira, casaVaranda, cabana, barraca, tenda,
galpao, fabrica, caixaDagua, palanque, ponte, forte, cerca, porteira, mastro, cruzes, mina, predio, predioEcletico, loja, ruinaPredio,
sobrado, igreja, igrejaBarroca, quiosque, fachada, cortico, palacio); natureza e efeitos (arvore, arvoreSeca, arbusto, seringueira,
palmeira, pedras, grama, juncos, passaros, fogueira, fogo, fumaca, poeira, chuva, lua, estrelas, rioFaixa, nevoaChao, neblina);
objetos (cama, rede, cadeira, sofa, banco, mesaBar, escrivaninha, lousa, retrato, estante, jornal, livro, pergaminho, cavalete,
balanca, dinheiro, barril, saco, escada, lupa, telefone, gaiola, balde, lampiaoQuebrado, trilhos, barricada, pedraVoando, tiro,
pacienteCama, bracoVacina…); infográficos (mapaReal, grade, barras, degraus, rota, marcador); fundos (cidade, noite, porto, baia,
campo, floresta, mata, plantacao, vila, acampamento, cava, interior, escritorio, hospital, tribunal, salaAula, cozinha, mapa, liso).
