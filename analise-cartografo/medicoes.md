# Medições automáticas — todos os quadros

Cada quadro dos vídeos (30 fps; o Lampião entrou em 01/12/2026) analisado em 480x270: corte, transformação da câmera entre quadros (zoom, deslocamento do centro
em px de 1080p, rotação), área que muda depois de compensar a câmera (o que se mexe dentro da cena), fluxo óptico por faixa da
tela e cor. Planos ≥ 2 s para as estatísticas de câmera e movimento. Scripts: `ferramentas/quadros.py`, `planos.py`, `estat.py`.

## Cortes e ritmo
| | Serra Pelada | Fordlândia | Césio-137 | Guerra do Paraguai | Lampião |
|---|---|---|---|---|---|
| duração (min) | 26,6 | 28,7 | 27,9 | 33,5 | 33,1 |
| planos | 217 | 343 | 244 | 166 | 376 |
| planos por minuto | 8,2 | 12,0 | 8,7 | 4,9 | 11,4 |
| duração do plano: p10 / p25 / mediana / p75 / p90 (s) | 1,6 / 3,3 / 5,6 / 9,6 / 14,7 | 1,8 / 2,9 / 4,1 / 5,9 / 8,5 | 1,7 / 3,3 / 4,7 / 7,4 / 11,6 | 3,5 / 4,7 / 8,8 / 16,2 / 26,9 | 1,9 / 2,9 / 4,2 / 6,2 / 8,2 |
| cortes secos de 1 quadro | 189 | 319 | 217 | 134 | 351 |
| mergulhos no preto (cartões/vinheta) | 23 | 19 | 23 | 31 | 23 |
| outras trocas graduais | 4 | 4 | 5 | 0 | 2 |

## Câmera
| | Serra Pelada | Fordlândia | Césio-137 | Guerra do Paraguai | Lampião |
|---|---|---|---|---|---|
| parada (< 0,25 %/s de zoom e < 3 px/s) | 15,3 % | 14,2 % | 15,7 % | 24,1 % | 21,3 % |
| aproxima / afasta | 58,4 % / 22,6 % | 61,4 % / 19,8 % | 58,1 % / 22,1 % | 51,9 % / 16,0 % | 49,1 % / 20,4 % |
| velocidade do zoom %/s: p25 / mediana / p75 / p90 | 0,36 / 0,87 / 1,88 / 4,86 | 0,37 / 1,16 / 3,55 / 9,18 | 0,32 / 0,83 / 2,46 / 6,74 | 0,15 / 0,53 / 1,12 / 2,50 | 0,20 / 0,57 / 1,41 / 3,40 |
| zoom total ao aproximar: mediana / p90 / máx | 1,06 / 1,40 / 3,20 | 1,07 / 1,64 / 50,00 | 1,06 / 1,70 / 23,29 | 1,06 / 1,40 / 2,58 | 1,04 / 1,23 / 20,20 |
| mergulhos (zoom > 30 % no plano) | 18,9 % | 18,8 % | 18,0 % | 11,1 % | 8,4 % |
| pan px/s: p25 / mediana / p75 / p90 | 2,2 / 6,0 / 26,7 / 79,8 | 3,2 / 9,9 / 33,7 / 96,7 | 2,6 / 6,9 / 25,5 / 83,6 | 1,2 / 4,1 / 11,3 / 46,2 | 1,9 / 4,5 / 12,7 / 39,4 |
| travellings > 500 px | 15,8 % | 10,9 % | 12,9 % | 11,7 % | 5,1 % |
| maior pan num plano (px) | 5293 | 1671 | 5069 | 3965 | 5163 |
| perfil do zoom (início/meio, fim/meio) | 0,37 / 0,32 | 0,89 / 0,98 | 0,89 / 0,86 | 0,22 / 0,66 | 0,91 / 0,93 |
| perfil do pan (início/meio, fim/meio) | 0,26 / 0,13 | 0,85 / 1,04 | 0,95 / 0,89 | 0,16 / 0,21 | 0,94 / 0,87 |
| rotação máx p95 (graus) | 0,62 | 0,62 | 1,10 | 0,56 | 1,03 |

**Tipo de movimento da câmera** (velocidade em 10 partes do plano): sino = começa parada, acelera, freia até parar;
freia = rápida no começo e para; acelera = o contrário; várias etapas = anda, para, anda (≥ 2 picos); constante = velocidade
parecida do começo ao fim; parada; irregular = o resto.

| | Serra Pelada | Fordlândia | Césio-137 | Guerra do Paraguai | Lampião |
|---|---|---|---|---|---|
| sino | 42,6 % | 14,2 % | 15,7 % | 29,6 % | 12,3 % |
| varias etapas | 17,9 % | 10,6 % | 12,0 % | 11,1 % | 17,1 % |
| constante | 4,2 % | 30,0 % | 23,5 % | 9,3 % | 21,9 % |
| freia | 8,4 % | 9,6 % | 13,4 % | 6,8 % | 12,0 % |
| acelera | 6,3 % | 7,3 % | 4,1 % | 7,4 % | 4,8 % |
| parada | 10,0 % | 10,9 % | 16,1 % | 22,8 % | 18,3 % |
| irregular | 10,5 % | 17,5 % | 15,2 % | 13,0 % | 13,8 % |

## Movimento dentro da cena (câmera compensada)
| | Serra Pelada | Fordlândia | Césio-137 | Guerra do Paraguai | Lampião |
|---|---|---|---|---|---|
| área que muda de um quadro para o seguinte, por plano: p25 / mediana / p75 / p90 (% da tela) | 0,03 / 0,09 / 0,28 / 0,56 | 0,02 / 0,09 / 0,27 / 0,88 | 0,02 / 0,08 / 0,22 / 0,60 | 0,01 / 0,05 / 0,13 / 0,28 | 0,01 / 0,07 / 0,23 / 0,52 |
| frequência dominante do movimento (Hz): p25 / mediana / p75 | 0,46 / 0,54 / 1,38 | 0,48 / 0,55 / 0,73 | 0,44 / 0,52 / 0,82 | 0,45 / 0,55 / 0,62 | 0,57 / 0,86 / 1,86 |
| paralaxe (diferença topo × base nos pans): mediana / p90 |x| | 0,001 / 0,31 | 0,001 / 0,39 | 0,001 / 0,29 | 0,006 / 0,40 | 0,001 / 0,31 |
| luz (0–255): p10 / mediana; planos escuros (< 60) | 63 / 132; 9,2 % | 72 / 136; 6,7 % | 59 / 137; 10,7 % | 57 / 134; 13,3 % | 68 / 143; 6,6 % |

**Onde a cena se mexe** (média da área que muda por quadro, grade 4×4 da tela, em % — linha de cima = topo da tela):

- Serra Pelada: [0,15 0,22 0,25 0,16] · [0,20 0,26 0,30 0,24] · [0,28 0,42 0,42 0,32] · [0,18 0,18 0,14 0,15]
- Fordlândia: [0,22 0,23 0,21 0,14] · [0,28 0,37 0,38 0,31] · [0,31 0,54 0,58 0,33] · [0,15 0,17 0,24 0,15]
- Césio-137: [0,26 0,27 0,32 0,27] · [0,26 0,33 0,40 0,34] · [0,24 0,36 0,41 0,34] · [0,12 0,19 0,23 0,15]
- Guerra do Paraguai: [0,06 0,15 0,16 0,08] · [0,11 0,18 0,18 0,12] · [0,10 0,21 0,19 0,12] · [0,03 0,04 0,04 0,02]
- Lampião: [0,15 0,21 0,21 0,13] · [0,17 0,36 0,41 0,26] · [0,18 0,46 0,53 0,25] · [0,08 0,31 0,30 0,13]
