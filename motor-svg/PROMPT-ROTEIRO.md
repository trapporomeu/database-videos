# Prompt para gerar o roteiro.json a partir da narração (estilo v2)

Cole no Claude (ou no Claude Code dentro desta pasta) junto com a narração de UM capítulo por vez.
30 min ≈ 300 planos → faça capítulo por capítulo (40–60 planos cada).

---

Escreva planos para o `roteiro.json` do motor SVG desta pasta. Leia antes `biblioteca.js` (peças) e o `roteiro.json` de exemplo.

## Regras de estilo (iguais às dos vídeos de referência)
1. **Plano a cada 4,5–6,5 s.** A duração acompanha a frase da narração que o plano cobre.
2. **Maioria dos planos é ABERTA**: pessoas pequenas (`h` 90–170), muito céu e chão, câmera quase parada
   (`cam.z` de 1 a 1,04). Médios (`h` 450–650) em ~25% dos planos. Próximos (`h` 850–950, pés fora do quadro) em ~10%.
   Detalhe de objeto (`cam.z` 1,6–2,2) de vez em quando.
3. **NÃO há legenda corrida nem palavra-chave na tela.** Os únicos textos são:
   - `cartao: {num, titulo}` no 1º plano de cada capítulo (dur 4,5 s);
   - `local: {titulo, sub}` (lugar + época) na 1ª vez que a história chega a um lugar, canto inferior esquerdo;
   - `placa: {nome, funcao, lado:"esq"|"dir"}` na 1ª aparição de uma pessoa histórica, em plano médio/próximo dela;
   - `papel: {sup, titulo}` (cartão creme com data em cima) para datas/decisões importantes — no máx. 1 a cada 8 planos.
4. **Transição**: padrão é corte seco. `"transicao":"mergulho"` (preto curto) na virada de assunto, ~1 a cada 5 planos.
5. **Fundos**: `cidade` (casario colonial, morros, sol com halo), `porto` (baía, morros, água), `campo`, `interior`
   (parede clara, lambri, piso). Mude `semente`, `ceu` (dia, tarde, poente, nublado, noite, chuva), `sol:[x,y,r]` ou `sol:false`.
   Para noite some `{"t":"tom","cor":"#14203A","op":0.35}` e `lampioes` com `acesos:true`.
   Para paredes vistas de perto use `{"t":"fachada","cor":…,"vaos":[{"tipo":"porta"|"janela","x":…,"w":…}]}`.
6. **Pessoas**: `pessoa` com `braco` = baixo | cruzado | segurar | apontar | erguido | cabeca | costas | picareta;
   `anda:true` + `mv:[dx,0]` para caminhar; `cls:"balanco"` (respira) ou `"pular"` (protesto).
   Roupas: `camisa`, `paleto`, `calca`, `vestido`, `suspensorio`, `chapeu` = palha | coco | cartola | boina | kepi | feminino | touca | bone.
   `multidao` com `semente` diferente a cada plano; `uniforme:[paletó, calça, chapéu]` para tropas; `braco:"mix"` para filas.
7. Fatos: só use datas, nomes e números que estiverem na narração.

Formato de um plano:
```json
{"dur":5.4, "local":{"titulo":"Rio de Janeiro","sub":"1904"}, "transicao":"mergulho",
 "cam":{"z":[1,1.04],"c":[[960,540],[1000,540]]},
 "el":[{"t":"fundo","nome":"cidade","semente":21,"postes":[260,900,1540]},
       {"t":"multidao","n":9,"x0":60,"x1":1860,"y":930,"h":130,"semente":5,"anda":true,"mv":[90,0],"dir":1}]}
```
Responda só com a lista JSON dos planos do capítulo.

## Biblioteca ampliada (abra `catalogo.html` para ver tudo animado)
- **Movimentos da pessoa**: `anda:true` (andar medido: passo 0,63 s, anda sozinho a 0,3×altura/s — use `vel:0` para andar no lugar),
  `anda:"correr"`, `fala:true` (cabeça mexe), `braco`: picareta | pa | aperto | gesto | ombro (+`saco:true`) | erguido | cruzado | segurar | apontar | cabeca | costas,
  `sentado:true`, `crianca:true`, `mochila:true`, `bengala:true`. Multidão: `sinc:true` (marcha sincronizada), `criancas`, `mochilas`, `sacos`, `fala` (proporções 0–1).
- **Veículos**: carro, jipe, caminhao(`gente:true`), bicicleta, onibus, locomotiva(`vagoes`), barco, vapor (roda lateral girando), canoa (remando), cavalo(`cavaleiro:{...}`), aviao, bonde, carroca, navio. Use `vel` (px/s) para se moverem sozinhos.
- **Construções**: casaMadeira(`palafita`), casaVaranda, cabana, barraca, tenda, galpao, fabrica, caixaDagua, palanque(`faixa`), ponte, forte, cerca, porteira, mastro (bandeira tremulando), cruzes, mina, predio, loja(`texto`), ruinaPredio, sobrado, igreja, fachada.
- **Natureza/efeitos**: arvore, arvoreSeca, arbusto, seringueira(`corte`), palmeira, matas, pedras, grama, juncos, passaros, fogueira(`panela`), fogo, fumaca, poeira, chuva, lua, estrelas, rioFaixa, nuvem.
- **Objetos**: cama, rede, cadeira, sofa, escrivaninha, lousa, retrato, estante, tv, radio, geladeira, fogao, vaso, ventilador, jornal(`manchete`), livro, pergaminho(`sup,titulo,sub`), cavalete, balanca, ouro, dinheiro, barril(`radio`), pneus, saco, escada, lupa, telefone, guardaSol, detector, capsula, mesa, quadro, relogio, janela, cartaz, letreiro, corda, trouxa, rato.
- **Infográficos/mapa**: fundo `mapa` + `terra` (massa de terra por semente ou `pts`), `rota` (tracejado animado), `marcador`; `grade` (bonecos com `destaques`); `degraus`.
- **Fundos**: cidade, noite, porto, campo, floresta(`rio`), vila (casas de madeira + asfalto), acampamento, cava, interior, tribunal, salaAula, cozinha, mapa, liso.

## Peças novas (v6)
- **Revolta urbana / saúde / poder**: lampiaoQuebrado, trilhos(`arrancado`), barricada, pedraVoando(`x0,y0,x1,y1,alt,per`), tiro (clarão), balde, gaiola (ratos), pacienteCama(`marcas`), bracoVacina (close com lanceta), palacio, morroPao, ilhaForte, mapaBrasil(`k,rota,marcadores:[{ll:[lon,lat],texto}]`).
- **Poses novas**: `braco:"arremessar"`, `"discursar"`, `"mirar"` (fuzil), `"cartaz"` (+`texto`).
- **Revisão 2**: mapaPapel(`rotulo,mao`), nevoaChao, neblina; fundos `mata` (floresta com névoa), `plantacao`, `escritorio` (tábuas + mapa na parede), `hospital`, `baia` (baía com morro).
- Cartela do canal entra sozinha antes do capítulo I (montar.py).
