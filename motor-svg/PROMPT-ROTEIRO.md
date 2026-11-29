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
