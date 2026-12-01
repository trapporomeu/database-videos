# Prompt: thumbnail e título (gerados junto com o vídeo)

Referência medida: `thumbnails-referencia.json` (as 4 thumbnails do canal de referência, com links, medidas do texto e padrões).
Gerador: `thumbnail.py` + `thumbnail.html`. Dois jeitos de fazer a arte:
- **Arte por IA (padrão escolhido pelo Romeu)**: a ilustração é gerada no ElevenLabs (conector do Claude, gasta créditos dele) e o
  gerador só põe o título por cima, com a nossa fonte e medidas. Exemplo pronto: `thumb-revolta-ia.json`. Veja a seção abaixo.
- **Peças do motor**: a cena é montada com as mesmas peças do vídeo. Exemplo pronto: `thumb-revolta.json`. Use se o ElevenLabs
  não estiver conectado, se faltar crédito, ou se o Romeu pedir.

## Quando
Logo depois de montar os planos (Passo 3 do PROMPT-MESTRE), antes de gravar o MP4. A thumbnail usa as peças do
`pecas-<tema>.js`, então ela sai no mesmo estilo do vídeo. Entregue **3 variantes** (o YouTube Studio deixa testar até 3 em
"Testar e comparar") e **3 títulos**.

## O que a thumbnail precisa ter (medido na referência)
1. **Uma ideia só**, legível no celular. Escolha uma das 4 fórmulas:
   - **antes × depois** — duas metades com divisa branca inclinada e rótulos nos cantos de baixo ("1983" / "HOJE");
   - **confronto** — dois lados frente a frente, cada um com sua bandeira, o centro livre (sol, fogo, fumaça);
   - **paradoxo** — algo fora do lugar (casas americanas na Amazônia) com o protagonista de meio corpo numa borda olhando;
   - **rosto com emoção** — personagem grande com expressão (`expressao: "susto"|"raiva"|"triste"|"grito"|"sorriso"`) no meio
     da ação que resume o vídeo.
2. **Personagens grandes**: cabeça e tronco ocupando 40–70 % da altura (`h` 600–850 com `y` 1150–1230), no terço de baixo e nas
   laterais. Rosto sempre visível: nada de braço erguido na frente da cara (use `braco: "apontar"` ou `"gesto"`).
3. **Terço de cima livre** para o texto (céu). Nenhuma cabeça acima de y≈400 (em 1920×1080).
4. **Texto (o gerador já aplica as medidas; fonte Bricolage Grotesque 800)**: 1 a 3 palavras em maiúsculas, centralizadas no alto. Duas linhas = 1ª branca
   menor + 2ª grande dourada (`destaque: 2`) ou branca (`destaque: 0`); uma linha = "LUGAR, ANO". O texto **não repete o título**
   do vídeo: complementa (tema, lugar e ano, ou o paradoxo).
5. Bandeira do país quando ajuda a identificar; luz quente (pôr do sol, fogo) ou céu azul limpo. O gerador satura um pouco mais
   que o vídeo. Sem setas, círculos, logotipo ou moldura. Deixe o canto inferior direito sem nada importante (o YouTube põe a
   duração ali), salvo um rótulo curto.

## Arte por IA (ElevenLabs)
1. Uma geração de imagem custa ~190 créditos (`gpt-image-2.5-sunburst`, 16:9, 1K = 1280×720). Veja o saldo com
   `account_get_usage` e faça **uma** geração por cena; nunca repita a chamada para "tentar de novo" (cobra outra vez).
   Se quiser mais de uma cena, mude o prompt e gere outra, uma de cada vez, mostrando ao Romeu.
2. Prompt (em inglês, funciona melhor), seguindo as regras de composição acima:
   ```
   Wide 16:9 YouTube thumbnail background (no text, no letters, no logos anywhere). Flat 2D vector illustration in the
   style of a calm history-explainer cartoon: simple shapes, soft shading, warm palette, friendly rounded characters with
   expressive faces.
   Scene: <lugar, ano, hora do dia; a ação que resume o vídeo; quem está em cada lado, roupas da época, expressões>.
   Composition: characters large in the lower half and on both sides, faces clearly visible; the top third of the image
   is open sky left empty for a title.
   ```
   Confira datas, uniformes, roupas e lugares com a pesquisa do vídeo antes de gerar. Nada de pessoa real reconhecível
   (políticos da época entram como personagens genéricos, sem tentar parecer a foto).
3. Baixe a imagem (`creative_get_generations` → `full_res_url`) para `motor-svg/thumbs-ia/<tema>-ia-1.png`. Se a rede
   bloquear esse endereço, use a prévia (1024×576) ampliada para 1280×720 como rascunho e peça ao Romeu que baixe a imagem
   final pelo link do flow para a mesma pasta; depois gere de novo.
4. `thumb-<tema>-ia.json`:
   ```json
   {"imagem": "thumbs-ia/<tema>-ia-1.png", "sombra": 0.4, "posx": 0.625,
    "variantes": [{"linha1": "REVOLTA DA", "linha2": "VACINA", "destaque": 2},
                  {"linha1": "OBRIGADOS A", "linha2": "VACINAR", "destaque": 2},
                  {"linha1": "O RIO EM", "linha2": "GUERRA", "destaque": 2}]}
   ```
   `imagem` = arte de fundo (cobre 1280×720); `foco` = posição do recorte se a imagem não for 16:9 (ex.: `"50% 30%"`);
   `sombra` = escurece o terço de cima para o título ler melhor (0 desliga, padrão 0.45); `posx` = centro horizontal do
   título (0 a 1, padrão centro): mova o título para o céu livre quando ele cobrir rosto, punho erguido ou o gesto principal;
   `grade_imagem` (opcional) = filtro CSS só na arte. As 3 variantes usam a mesma arte com textos diferentes; se houver mais
   de uma arte, ponha `imagem` dentro de cada variante.
5. `python thumbnail.py thumb-<tema>-ia.json` e confira o mosaico como abaixo.

## Arquivo `thumb-<tema>.json` (peças do motor)
```json
{
  "roteiro": "roteiro.json",
  "variantes": [
    {"layout": "titulo", "linha1": "REVOLTA DA", "linha2": "VACINA", "destaque": 2,
     "plano": {"el": [ ...peças como num plano do vídeo... ], "cam": {"z": [1.12, 1.12], "c": [[960, 600], [960, 600]]}}, "t": 0.5},
    {"layout": "titulo", "linha1": "RIO, 1904", "plano": 37},
    {"layout": "antes_depois", "linha1": "RIO DE", "linha2": "JANEIRO", "plano": 69, "planoB": 2, "rotulos": ["ANTES", "DEPOIS"]}
  ]
}
```
- `plano`: um número (usa o plano do `roteiro.json` do vídeo) ou um plano escrito para a thumbnail (o melhor: compor de propósito,
  com personagens grandes). `t` = momento do plano (0 a 1). `planoB`/`tB` = lado direito do antes × depois; `divisa: [0.515, 0.47]`
  = onde a linha branca corta o alto e a base. `cam` substitui a câmera do plano (use zoom fixo, `z: [1.1, 1.1]`).
- `grade` (opcional): filtro de cor, padrão `saturate(1.35) contrast(1.08) brightness(1.03)`.

## Gerar e conferir
```bash
cd motor-svg
python thumbnail.py thumb-<tema>.json    # -> thumbnail-<tema>-1.jpg, -2.jpg, -3.jpg (1280x720) + thumbnail-<tema>-mosaico.jpg
```
Abra o **mosaico** (cada variante grande e em tamanho de celular) e confira: o texto se lê no tamanho pequeno? dá para entender a
ideia em 1 segundo? algum rosto ficou atrás do texto ou cortado? Corrija e gere de novo. Para ver no navegador:
`thumbnail.html?s=thumb-<tema>&v=0&p=pecas-<tema>`.

## Títulos (3 opções)
Formas usadas pela referência (que troca o título depois de publicar para testar):
- "TEMA EM MAIÚSCULAS: complemento em minúsculas" (ex.: "SERRA PELADA: a cava que virou um lago");
- uma afirmação forte toda em maiúsculas (ex.: "O PIOR ACIDENTE RADIOLÓGICO DA HISTÓRIA FOI NO BRASIL");
- promessa de completude ("…: a história completa").
Até ~60 caracteres; sem clickbait falso (a afirmação precisa ser verdade e ter fonte). Título e texto da thumbnail se completam.
