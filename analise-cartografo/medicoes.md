# Medições automáticas — todos os quadros

Cada quadro dos vídeos (30 fps) analisado em 480x270: corte, transformação da câmera entre quadros (zoom, deslocamento do centro
em px de 1080p, rotação), área que muda depois de compensar a câmera (o que se mexe dentro da cena), fluxo óptico por faixa da
tela e cor. Planos ≥ 2 s para as estatísticas de câmera e movimento. Scripts: `ferramentas/quadros.py`, `planos.py`, `estat.py`.

## Cortes e ritmo
| | Serra Pelada | Fordlândia |
|---|---|---|
| duração (min) | 26,6 | 28,7 |
| planos | 217 | 343 |
| planos por minuto | 8,2 | 12,0 |
| duração do plano: p10 / p25 / mediana / p75 / p90 (s) | 1,6 / 3,3 / 5,6 / 9,6 / 14,7 | 1,8 / 2,9 / 4,1 / 5,9 / 8,5 |
| cortes secos de 1 quadro | 189 | 319 |
| mergulhos no preto (cartões/vinheta) | 23 | 19 |
| outras trocas graduais | 4 | 4 |

## Câmera
| | Serra Pelada | Fordlândia |
|---|---|---|
| parada (< 0,25 %/s de zoom e < 3 px/s) | 15,3 % | 14,2 % |
| aproxima / afasta | 58,4 % / 22,6 % | 61,4 % / 19,8 % |
| velocidade do zoom %/s: p25 / mediana / p75 / p90 | 0,36 / 0,87 / 1,88 / 4,86 | 0,37 / 1,16 / 3,55 / 9,18 |
| zoom total ao aproximar: mediana / p90 / máx | 1,06 / 1,40 / 3,20 | 1,07 / 1,64 / 50,00 |
| mergulhos (zoom > 30 % no plano) | 18,9 % | 18,8 % |
| pan px/s: p25 / mediana / p75 / p90 | 2,2 / 6,0 / 26,7 / 79,8 | 3,2 / 9,9 / 33,7 / 96,7 |
| travellings > 500 px | 15,8 % | 10,9 % |
| maior pan num plano (px) | 5293 | 1671 |
| perfil do zoom (início/meio, fim/meio) | 0,37 / 0,32 | 0,89 / 0,98 |
| perfil do pan (início/meio, fim/meio) | 0,26 / 0,13 | 0,85 / 1,04 |
| rotação máx p95 (graus) | 0,62 | 0,62 |

**Tipo de movimento da câmera** (velocidade em 10 partes do plano): sino = começa parada, acelera, freia até parar;
freia = rápida no começo e para; acelera = o contrário; várias etapas = anda, para, anda (≥ 2 picos); constante = velocidade
parecida do começo ao fim; parada; irregular = o resto.

| | Serra Pelada | Fordlândia |
|---|---|---|
| sino | 42,6 % | 14,2 % |
| varias etapas | 17,9 % | 10,6 % |
| constante | 4,2 % | 30,0 % |
| freia | 8,4 % | 9,6 % |
| acelera | 6,3 % | 7,3 % |
| parada | 10,0 % | 10,9 % |
| irregular | 10,5 % | 17,5 % |

## Movimento dentro da cena (câmera compensada)
| | Serra Pelada | Fordlândia |
|---|---|---|
| área que muda de um quadro para o seguinte, por plano: p25 / mediana / p75 / p90 (% da tela) | 0,03 / 0,09 / 0,28 / 0,56 | 0,02 / 0,09 / 0,27 / 0,88 |
| frequência dominante do movimento (Hz): p25 / mediana / p75 | 0,46 / 0,54 / 1,38 | 0,48 / 0,55 / 0,73 |
| paralaxe (diferença topo × base nos pans): mediana / p90 |x| | 0,001 / 0,31 | 0,001 / 0,39 |
| luz (0–255): p10 / mediana; planos escuros (< 60) | 63 / 132; 9,2 % | 72 / 136; 6,7 % |

**Onde a cena se mexe** (média da área que muda por quadro, grade 4×4 da tela, em % — linha de cima = topo da tela):

- Serra Pelada: [0,15 0,22 0,25 0,16] · [0,20 0,26 0,30 0,24] · [0,28 0,42 0,42 0,32] · [0,18 0,18 0,14 0,15]
- Fordlândia: [0,22 0,23 0,21 0,14] · [0,28 0,37 0,38 0,31] · [0,31 0,54 0,58 0,33] · [0,15 0,17 0,24 0,15]
