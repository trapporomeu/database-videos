# Banco de dados de estilo + motor SVG — canal Curva de Nível

> **Claude novo, sem memória? Cole o [`PROMPT-INICIAL.md`](PROMPT-INICIAL.md).** Ele conecta o Claude a este repositório.
>
> **Comece por [`PROMPT-MESTRE.md`](PROMPT-MESTRE.md)**: o passo a passo do tema ao vídeo pronto, ligando este banco, o site SVG (`motor-svg/`), os prompts e as ferramentas.

Referência de estilo medida: Cartógrafo (@cartografohistoria).

Catálogo para recriar o estilo visual dos vídeos ilustrados em 2D. Cada item tem uma descrição e um trecho de prompt (`prompt`) para colar no gerador.

## Arquivos
| Arquivo | Conteúdo |
|---|---|
| `personagens.json` | Regras do desenho de personagens + 47 tipos de personagem |
| `objetos.json` | 52 objetos, veículos e adereços |
| `cenarios.json` | Regras de composição + 38 cenários |
| `textos-e-placas.json` | Títulos, rodapés, placas de pergaminho, cartões de capítulo, balão final |
| `paleta-e-luz.json` | Cores aproximadas e regras de luz |
| `estrutura-transicoes-e-camera.json` | Estrutura do vídeo, transições, câmera |
| `fontes-e-tipografia.json` | Fontes (Fraunces, Barlow), cores e estilos de texto |
| `transicoes-capitulos.json` | Transição entre capítulos medida (tempos), lista de capítulos |
| `linha-do-tempo-completa.json` | Cena a cena dos 4 vídeos (a cada 10 s: SP 160, GP 200, FO 170, CE 168 entradas; GP/FO/CE também têm entradas de 30 s mescladas) |
| `estatisticas-cortes-e-audio.json` | Cortes por minuto, duração dos planos, loudness (-14 LUFS), silêncios |
| `videos-analisados.json` | Linha do tempo dos vídeos vistos |

## Como usar
1. Escolha o assunto e o roteiro.
2. Para cada cena, copie o campo `prompt` do personagem, objeto, cenário e texto que combina.
3. Cole junto com as regras gerais (`regras_gerais_do_estilo`, `regras_de_composicao`, `paleta-e-luz.json`).

## Limites
- Os quadros foram vistos de forma estática. O movimento é inferido.
- Cores são aproximações.
- Os 4 vídeos foram vistos em quadros a cada 10 s (MP4 1080p); detalhes entre quadros podem ter passado.
- Cortes: detecção automática (limiar 0.3); panorâmicas lentas e fades não contam como corte.
- Áudio: só volume e silêncio; sem transcrição.
- Capítulos ainda não localizados estão listados em `transicoes-capitulos.json`.
- Fontes identificadas por comparação visual, não por arquivo.
- Nomes de personagens reais (Curió, Ford, etc.) vêm das placas dos próprios vídeos; os desenhos são estilizados.

## especificacoes-medidas.json (novo)
Medidas numéricas (% do quadro 1920x1080) de proporção de figura, linha de horizonte, faixa de chão, sombras, cores por elemento e legendas. Use junto com paleta-e-luz.json ao montar o estilo.js do site SVG: quanto mais o SVG seguir esses números, mais próximo do estilo (não é cópia pixel a pixel).

## biblioteca-svg.json (novo)
Catálogo de todas as peças SVG (133), poses de braço, opções de pessoa e animações do motor (pasta `motor-svg/` no repositório).
O catálogo visual animado está em `motor-svg/catalogo.html`.

## movimentos-medidos.json
Medidas de andar, correr e câmera tiradas dos vídeos de referência (ver arquivo).

## Fluxo completo (tema → vídeo)
`motor-svg/PROMPT-NARRACAO.md` → `blocos-<tema>.json` → `python montar.py` → `python render.py --audio narracao.wav`.
Exemplo pronto: `motor-svg/blocos-revolta.json` (A Revolta da Vacina, ~10 min).

## fogo-medido.json (motor v9)
Como é o fogo da referência, medido quadro a quadro: línguas em forma de folha com 3 cores chapadas (laranja, âmbar, creme),
tremulando cada uma a ~3,7 Hz, sobre toras, com discos de brilho e brasas; à noite o fogo não escurece. Peças `fogo`, `fogo2`
e `fogueira` refeitas nesse padrão.

## thumbnails-referencia.json + motor-svg/PROMPT-THUMBNAIL.md + motor-svg/thumbnail.py
As 4 thumbnails da referência (links, títulos, composições) medidas pixel a pixel: texto no alto em sans pesada (Bricolage Grotesque 800),
1ª linha branca ~62 px, 2ª linha dourada #E8AE4C ~108 px, contorno #29241E de ~15 px; fórmulas antes × depois, confronto,
paradoxo e rosto com emoção. `thumbnail.py thumb-<tema>.json` gera 3 variantes 1280×720 com as peças do motor e um mosaico
em tamanho de celular. Exemplo: `motor-svg/thumb-revolta.json` → `thumbnail-revolta-1..3.jpg`.

## estrutura-narrativa-medida.json
Molde da narração medido em transcrições dos 4 vídeos de referência: 133 palavras por minuto de vídeo, abertura fria de ~25 s,
4–5 perguntas-gancho, capítulo I em ~1:05–1:20, 9–15 capítulos de ~2,4 min que terminam em gancho, mito × fato, plante e colha,
pedidos de comentário no meio, capítulo "hoje", fecho espelhado e pedidos finais. Só medidas e funções (as transcrições não ficam
no repositório). Usado pelo `motor-svg/PROMPT-NARRACAO.md`.

## palavras-chave-medidas.json (v7)
Como e quanto aparecem as **chamadas** (palavra-chave no canto superior esquerdo: 0,4–0,7 por minuto, média 0,42) e as
**perguntas-gancho** da abertura (2–4 no primeiro minuto, palavra por palavra). Campos `chamada` e `pergunta` do motor.

## motor-svg v7
Vídeo de 26 min (A Revolta da Vacina) gerado por `motor-svg/gerar_revolta_longa.py`; mapas com geografia real (`geo-dados.js`,
Natural Earth, domínio público); atuação (joelho, conversa), profundidade (primeiro plano, paralaxe, câmera que acompanha),
noites mais claras, peças sob medida por vídeo (`pecas-<tema>.js`) e verificador de mistura de cenas (`analise/mistura.py`).

## camera-efeitos-medidos.json (v8)
Câmera medida em 1003 planos dos 4 vídeos (zoom lento ~1 %/s em velocidade constante, mira no assunto, travellings em panorama,
mergulhos de mapa), ângulos e efeitos (chuva, fogo, fumaça, halos, sirene, cone de luz, vinheta) e estilo dos mapas Natural Earth.
Voz: `motor-svg/voz_voicebox.py` gera a narração no Voicebox local.

## instaladores/
`instalar-mcp-voicebox.bat` (+ `.ps1`): dois cliques no Windows instalam o MCP do Voicebox no Claude Code e, se você quiser, no app
Claude para desktop. O Voicebox em si se baixa em voicebox.sh.

## EFEITOS-SONOROS.md / efeitos-sonoros.json
84 efeitos sonoros comuns em documentários de história e geografia (transições, mapas, clima, cidade e época, guerra, ciência,
atmosfera), com quando usar, a peça do motor que pede o som, camada, volume em relação à voz, duração, termo de busca e onde baixar
com licença adequada para canal monetizado.

## Voz do canal
Perfil **"Adam Narrador"** no Voicebox (voz do Romeu), motor Qwen3-TTS 1.7B — padrão do `motor-svg/voz_voicebox.py`.
