# Prompt: narração → planos (`blocos-<tema>.json`) — motor SVG v7

Cole no Claude (ou no Claude Code dentro desta pasta) junto com a narração. Para 25–30 min, faça **capítulo por capítulo**
(25–40 planos cada). Leia antes `gerar_revolta_longa.py` (exemplo completo de 27 min), `catalogo.html` (todas as peças animadas)
e o `banco/biblioteca-svg.json` do repositório.

---

## 1. Ritmo e enquadramento (medido nos vídeos de referência)
1. **Um plano a cada ~7 s** (4,5–9 s). 25–30 min ≈ 210–260 planos. Bloco longo (mais de ~19 palavras por plano) ganha
   mais um plano — de preferência um **corte de aproximação** da mesma cena (`cortes()` em `gerar_revolta_longa.py` faz isso sozinho).
2. **Maioria ABERTA**: pessoas pequenas (`h` 90–190), muito céu e chão, câmera quase parada (`cam.z` de 1 a 1,05; zoom medido ≈ 1,1 %/s).
   Médios (`h` 450–650) em ~25 %. Próximos (`h` 820–950, pés fora do quadro) em ~10 %. Detalhe de objeto (`z` 1,6–2,2) às vezes.
   22 % dos planos têm câmera parada; o resto faz zoom lento ou panorâmica lenta (mediana 14 px/s).
3. **Mistura de cenas**: ~27 % do tempo em exteriores de dia (medido na referência). Os outros números são referência aproximada:
   ~20 % noite/entardecer · ~20 % interiores · 10–15 % mapas e infográficos · o resto detalhes, documentos e retratos. Rode `python analise/mistura.py blocos-<tema>.json` para conferir.
4. **Transição**: corte seco é o padrão. `"transicao":"mergulho"` (preto curto) na virada de assunto, ~1 a cada 6 planos.

## 2. Textos na tela (só estes)
| Campo | Onde fica | Quando usar |
|---|---|---|
| `cartao:{num,titulo}` (no bloco) | centro, numeral dourado + título | abre cada capítulo (8–10 capítulos em 25–30 min) |
| `local:{titulo,sub}` | canto inferior esquerdo, barra dourada | 1ª vez que a história chega a um lugar/data |
| `placa:{nome,funcao,lado}` | canto inferior | 1ª aparição de uma pessoa histórica, em plano médio/próximo |
| `papel:{sup,titulo}` | cartão creme no alto | datas e decisões importantes — no máx. 1 a cada 8 planos |
| **`chamada:{titulo,sub,de,ate}`** | **canto superior esquerdo** — palavra-chave branca e dourada, fio dourado curto, subtítulo pequeno | **0,4–0,7 por minuto depois da abertura** (média medida 0,42/min; ~15 em 27 min), 5–6 s cada, na virada de tema. `titulo` em 1–2 linhas separadas por `\|`, palavra dourada entre `<b>` `</b>`: `"O CANHÃO\|DE <b>MENTIRA</b>"` |
| **`pergunta:{texto,de,ritmo}`** | **centro superior**, aparece palavra por palavra | **só na abertura: 2–4 perguntas no 1º minuto** (ganchos). Palavras-chave em `<b>` ficam douradas: `"UMA GUERRA POR CAUSA DE <b>UMA VACINA</b>?"` |

Não existe legenda corrida. A cartela do canal entra sozinha antes do capítulo I (montar.py).

## 3. Mapas com geografia real (`mapaReal`)
Contornos reais do Natural Earth (domínio público) em `geo-dados.js`: 242 países (código ISO3), 27 estados (UF) e 462 rios.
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
- Poses (`braco`): baixo, cruzado, segurar, apontar, erguido, cabeca, costas, picareta, pa, ombro (+`saco`), aperto, gesto,
  arremessar, discursar, mirar (fuzil), cartaz (+`texto`). `fala:true` mexe a cabeça. `cls:"balanco"` (respira) ou `"pular"` (protesto).
- **Conversa**: `{"t":"conversa","x":960,"y":990,"h":330,"a":{…pessoa},"b":{…pessoa}}` — duas pessoas sentadas a uma mesa de bar, falando e gesticulando.
- Peças de cena para sentar: `banco`, `mesaBar` (`copos:true`), `cadeira`, `sofa`.
- Multidão: `semente` diferente a cada plano; `uniforme:[paletó,calça,chapéu]` para tropas; `sinc:true` marcha; `braco:"mix"`.

## 5. Profundidade
- **Primeiro plano escuro nas bordas**: `{"t":"frente","tipo":"arbustos"|"folhas"|"poste"|"multidao","lado":"esq"|"dir"|"ambos"}`
  — use em ~1 a cada 6 planos abertos; ele se move mais que a câmera (paralaxe).
- **Camadas**: `{"t":"camada","prof":0.7,"el":[…]}` — `prof` < 1 = longe (move menos), > 1 = perto (move mais).
- **Câmera que acompanha**: `"cam":{"z":[1.1,1.1],"c":[[700,560],[700,560]],"seguir":60}` (px/s) para seguir quem anda.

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
