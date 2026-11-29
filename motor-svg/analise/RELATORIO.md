# Relatório de análise: referência × motor SVG

Tudo medido por código (pasta `analise/`). Referência: 519 quadros válidos (1 a cada 10 s dos 4 vídeos, 480×270).
Motor: 90 quadros (3 por plano) renderizados direto do `index.html?render`.

## Como rodar
```bash
python analise/metricas.py <pasta_quadros_ref> ref.json      # quadros .jpg 480x270
python analise/amostras.py it                                # renderiza o motor (precisa do index.html servido em :8765)
python analise/metricas.py it meu.json
python analise/compara.py meu.json      # geral
python analise/subconj.py meu.json      # por tipo: exterior de dia / outros / noite
python analise/ceu.py it                # fração de céu
python analise/camera.py                # movimento de câmera da referência (ORB + afim)
```

## Métricas
L (luminosidade Lab), Lstd (contraste), chroma e sat (saturação), a/b (verde-vermelho / azul-amarelo),
bordas (densidade Canny = quantidade de detalhe), vinheta (luz dos cantos ÷ centro), grão (ruído em áreas lisas),
cores (nº de cores relevantes), Ltopo/Lbase (luz do terço de cima/baixo), fração de céu.

## Evolução (mediana; diferença em relação à referência)
| métrica | v2 (antes) | v3 (depois) |
|---|---|---|
| luminosidade | +8,0 % | **+0,6 %** |
| saturação | −33,8 % | **−2,5 %** |
| chroma | −21,6 % | **+5,3 %** |
| amarelo (b) | −25,9 % | **+8,1 %** |
| vinheta | +20,5 % (fraca) | **+7,6 %** |
| chão (Lbase) | +14,4 % (claro) | **+2,4 %** |
| detalhe (bordas) | −11,8 % | −7,1 % |
| exterior de dia, luz do chão | +26,9 % | **+4,3 %** |
| fração de céu | 0,42 × 0,33 | **0,36 × 0,33** |

## O que foi mudado por causa dos números
1. **Gradação global** no SVG: `saturate(1.25) contrast(1.04) brightness(.95)` (variável CSS `--grade`).
2. **Vinheta** mais forte (cantos ≈ 76 % da luz do centro, como na referência).
3. **Chão** mais escuro e quente (#B89A70) com degradê radial forte e detalhes (pedrinhas, marcas, grama opcional).
4. **Céus**: poente menos laranja; noite cinza-neutra (na referência a noite é cinza, não azul-marinho) + véu escuro 60 %.
5. **Horizonte** mais alto (menos céu).
6. **Ritmo**: plano médio da referência ≈ 7 s (cortes/min: 2,4 a 7,8 conforme o vídeo) → planos ×1,4.
7. **Câmera** (referência): zoom mediano 1,1 %/s, pan mediano 14 px/s (p90 190 px/s), 22 % dos planos parados.
8. **Composição de plano aberto**: casario em escala 0,5, com vazios e árvores, muito chão vazio (como a vila colonial da referência).
9. **Filas**: multidão em 2 fileiras sobrepostas + corda com postes (como a fila de trabalhadores da referência).

## Diferenças que continuam (próximos passos)
- **Mistura de planos**: na referência só 27 % são exteriores de dia; 59 % são interiores, mapas, cartões e cenas quentes.
  O motor ainda não tem **mapas** nem **infográficos** (bonecos-ícone em grade) — são o maior item que falta.
- Detalhe (bordas) ainda 7 % abaixo: a referência tem mais objetos pequenos por cena.
- Personagens: poses de biblioteca, sem atuação; personagens históricos genéricos.
