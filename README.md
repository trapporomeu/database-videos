# Banco de dados de estilo — Cartógrafo (@cartografohistoria)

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
