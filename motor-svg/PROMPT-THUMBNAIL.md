# Prompt: thumbnail e título (gerados junto com o vídeo)

Referência medida: `thumbnails-referencia.json` (as 4 thumbnails do canal de referência, com links, medidas do texto e padrões).
Gerador: `thumbnail.py` + `thumbnail.html` (usam as mesmas peças do vídeo). Exemplo pronto: `thumb-revolta.json`.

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

## Arquivo `thumb-<tema>.json`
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
