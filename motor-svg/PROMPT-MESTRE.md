# PROMPT-MESTRE — do tema ao vídeo pronto (canal Curva de Nível)

Cole este arquivo no Claude (de preferência no **Claude Code**, aberto na pasta do repositório `database-videos`) e escreva só o tema.
Ele liga as quatro partes do sistema:

| Parte | Onde está | Para que serve |
|---|---|---|
| **Banco de estilo** | raiz do repo: `*.json` | medidas do estilo de referência: cores, luz, proporções, câmera, cortes, movimentos, textos, chamadas |
| **Site SVG (motor)** | `motor-svg/` (`index.html`, `motor.js`, `biblioteca.js`, `extensoes*.js`, `geo-dados.js`, `pecas-<tema>.js`, `catalogo.html`) | desenha e anima cada plano por tempo; o mesmo arquivo serve para assistir e para gravar |
| **Prompts** | `motor-svg/PROMPT-NARRACAO.md`, `motor-svg/PROMPT-ROTEIRO.md`, `motor-svg/PROMPT-THUMBNAIL.md` | pesquisa → narração → blocos/planos → thumbnail e títulos |
| **Ferramentas** | `motor-svg/montar.py`, `render.py`, `thumbnail.py`, `voz_voicebox.py`, `analise/*.py` | voz (Voicebox) e tempos, gravação do MP4, thumbnails, verificações |

---

## Passo 0 — perguntas e memória (sempre, antes de produzir)
O que você não souber, **pergunte** e espere a resposta. Antes, **consulte a memória** (memória do Claude, ou `respostas-do-romeu.md`
local se não houver memória) e pergunte só o que faltar. Guarde cada resposta: as **gerais** como regra fixa; as **de um vídeo só**
com a nota "vale só para este vídeo — pergunte de novo no próximo". Na primeira vez, faça todas; depois, só as do vídeo.
Gerais (uma vez): **voz** (voz padrão do Voicebox · "vou criar ainda, não gere a voz" · digitar o nome de um perfil — voz clonada só da
voz do Romeu ou de quem autorizou com amostra nova, nunca voz tirada de outro canal) · **aceleração NVIDIA (CUDA)** sim/não ·
**trilha** padrão (pad provisório, faixa própria ou nenhuma) · **efeitos sonoros** sim/não (`EFEITOS-SONOROS.md`) · **arte da thumbnail**: por IA no ElevenLabs (gasta créditos; o Romeu já escolheu esta) ou com as peças do motor.
De cada vídeo: **tema** e recorte · **duração** (≈ 139 palavras por minuto de vídeo com a voz no ritmo padrão 0,95, ~175 palavras/min de fala — `"ritmo"` no blocos, ver PROMPT-NARRACAO) ·
**peças sob medida**/fotos de referência · algo especial só deste vídeo.
Legenda não se pergunta: nunca há legenda na tela (só chamadas e perguntas da abertura); o `.srt` sai sempre separado.

## Passo 1 — pesquisa e narração
Siga `motor-svg/PROMPT-NARRACAO.md`. Entregue: narração em blocos, fontes de cada fato, lista de 4–5 perguntas-gancho (e onde cada uma é respondida), ~15 chamadas
(palavras-chave), lista de capítulos e lista de peças sob medida.
Antes de seguir, confira a narração contra o molde de `estrutura-narrativa-medida.json` (abertura fria ≤25 s, capítulo I até ~1:20,
todo capítulo fecha com gancho, toda pergunta-gancho respondida, 2–3 "plante e colha", capítulo "hoje", fecho espelhado).

## Passo 2 — peças sob medida
Crie `motor-svg/pecas-<tema>.js` (seção 7 do `PROMPT-ROTEIRO.md`), inclua em `index.html` e confira em `catalogo.html`.

## Passo 3 — planos
Siga `motor-svg/PROMPT-ROTEIRO.md` e escreva `motor-svg/gerar_<tema>.py` no modelo de `gerar_revolta_longa.py`:
- ~5–7 s por plano; câmera quase sempre em movimento lento e constante (zoom ~1 %/s mirando o assunto, deriva lateral), ~10 % travellings
  em panorama, ~14 % mergulhos grandes; ângulos: frontal na maioria, de cima para inserts, três-quartos para multidões (`camera-efeitos-medidos.json`);
- mistura de cenas (27 % do tempo em exteriores de dia); mapas Natural Earth (`mapaRef`, com mergulho mundo → país → cidade) sempre que a história mudar de lugar;
- efeitos quando a história pedir: `chuva2`, `fogo2` (fileira de chamas sobre toras) / `fogo` / `fogueira` (padrão de `fogo-medido.json`), `explosao`, `fumacaCanhao`, `halo`, `sirene`, `coneLuz`, `vinheta` em inserts;
- `chamada` 0,4–0,7/min; `pergunta` 4–5 só no 1º minuto; `cartao` por capítulo; `placa` na 1ª aparição de cada pessoa;
- atuação (conversas, reações, joelho no passo), profundidade (`frente`, `camada`, `cam.seguir`), noites claras o bastante (tom ≤ 0,35).
Use as medidas do banco: `especificacoes-medidas.json` (proporções, horizonte, cores), `movimentos-medidos.json` (andar, correr, câmera),
`estatisticas-cortes-e-audio.json` (ritmo, −14 LUFS), `palavras-chave-medidas.json` (chamadas e perguntas), `camera-efeitos-medidos.json`
(câmera, ângulos, efeitos, mapas), `fogo-medido.json` (fogo), `fontes-e-tipografia.json` (fontes: Bricolage Grotesque 800 nas
chamadas, perguntas e thumbnails), `biblioteca-svg.json` (peças).

## Passo 3b — thumbnail e títulos (sempre, junto com o vídeo)
Siga `motor-svg/PROMPT-THUMBNAIL.md` (medidas em `thumbnails-referencia.json`): escreva `motor-svg/thumb-<tema>.json` com 3 variantes
(antes × depois, confronto, paradoxo ou rosto com emoção; personagens grandes; 1–3 palavras no alto, 2ª linha dourada) e rode
`python thumbnail.py thumb-<tema>.json`. Confira o mosaico (tamanho de celular) e proponha 3 títulos.

## Passo 4 — montar, verificar e gravar
```bash
cd motor-svg
python gerar_<tema>.py
python montar.py blocos-<tema>.json            # voz, tempos, roteiro.json/.js, narracao.wav, legendas.srt, narracao.txt
python -m http.server 8765 &                   # para os verificadores e para assistir em http://127.0.0.1:8765
python analise/verifica_direcao.py roteiro     # 0 problemas = ninguém anda de costas
python analise/vida.py roteiro                 # movimento por plano: mediana >= 2 %, tempo parado <= 10 %, cenário <= 20 %
python analise/mistura.py roteiro.json         # mistura de cenas e chamadas
python render.py --workers 4 --jpg --audio narracao.wav --saida <tema>.mp4
```
Antes de entregar, abra 10–15 quadros espalhados (`render.py --de X --ate Y`) e confira textos, noites, mapas e direção.
Voz definitiva: com o Voicebox aberto, `python voz_voicebox.py --perfil "<perfil>"` gera `narracao/b001.wav…`; rode `montar.py` de novo
(os tempos se reajustam). Outra voz: salve os arquivos em `narracao/b001.mp3…` do mesmo jeito.

## Passo 5 — entregar e guardar
- Vídeo final em `videos/` (fora do git se passar de 100 MB) e `.srt` ao lado, mais as 3 thumbnails (`thumbnail-<tema>-1..3.jpg`,
  1280×720), o mosaico e os 3 títulos.
- Commit no repositório: `pecas-<tema>.js`, `gerar_<tema>.py`, `blocos-<tema>.json`, `thumb-<tema>.json`, peças genéricas novas e atualização de `biblioteca-svg.json`.

## Instalação do computador (uma vez)
- Python 3, ffmpeg e Playwright (`pip install playwright` e `playwright install chromium`) para `montar.py` e `render.py`.
- Voicebox (voicebox.sh) + `instaladores/instalar-mcp-voicebox.bat` (MCP no Claude Code; opcional no app Claude).

## Limites honestos
- O objetivo é **fidelidade de estilo** (proporções, cores, ritmo, movimentos medidos), não copiar desenhos específicos de outro canal.
  O vídeo é do Curva de Nível e não deve ser apresentado como de outro criador.
- Quadros de referência foram vistos a cada 10 s; movimentos finos foram medidos em trechos, não no vídeo inteiro.
- A voz provisória é robótica; para publicar, use voz definitiva (Voicebox).
- Não clonar vozes de terceiros nem copiar desenhos, textos ou vinhetas de outros canais.
