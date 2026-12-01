# Análise quadro a quadro dos vídeos de referência (Cartógrafo)
Pasta de anotações da análise completa dos 5 vídeos usados como referência de estilo (Serra Pelada, Fordlândia, Césio-137,
Guerra do Paraguai e, desde 01/12/2026, Lampião — 150 min, ~270 mil quadros a 30 fps). **Aqui só entram números e descrições**: nenhum quadro, áudio ou
trecho dos vídeos vai para o repositório. O objetivo é fidelidade de estilo (ritmo, movimento, recursos), não copiar desenhos.

## Como foi feito
1. **Revisão visual de todos os planos** (1.003 planos da 1ª detecção): um quadro do meio de cada plano, folha por folha,
   anotando o que se vê, o que se mexe e os textos/elementos. → `notas-SP.md`, `notas-FO.md`, `notas-CE.md`, `notas-GP.md`, `notas-LA.md` (376 planos).
2. **Medição automática de 100 % dos quadros** (480x270): corte, câmera (zoom, pan, rotação), área que se mexe com a câmera
   compensada, fluxo óptico por faixa da tela (paralaxe), cor. → `medicoes.md`, `dados/` (planos com curva de câmera,
   perfil de velocidade, movimento interno, paralaxe, luz; estatísticas; paleta de 14 cores por vídeo).
3. **Micromovimentos quadro a quadro** em 30 fps: textos (pergunta, chamada, papel, carimbo, etiqueta, placa, cartão,
   vinheta), mãos, perfis de câmera, pessoas (marcha, rosto/piscada, multidão), objetos (pneu, mão escrevendo), fogo, chuva,
   rota no mapa, partículas de brilho, fumaça, batalha naval, transições. → `micromovimentos.md`.
4. **Efeitos visuais** (2ª rodada): luz (flash, clarão, dia/noite, entardecer, luz apagando, relâmpago, sirene, vela),
   água (navio afundando, respingo, espuma, boiando, debaixo d'água, gota), fogo e fumaça em bolas, chuva, brilho de
   radiação, anéis de som, relógio/balão/máquina de escrever — com curvas medidas quadro a quadro. → `efeitos-visuais.md`.
5. **5º vídeo (Lampião)**: o que confirma e o que traz de novo, lado a lado com a média dos 4 → `lampiao-o-que-muda.md`.
6. **Resumos por tema**: `resumo-camera.md`, `resumo-textos-e-elementos.md`, `resumo-cenas-pessoas-objetos.md`,
   `resumo-estrutura-visual.md`, e a lista de trabalho `o-que-muda-no-nosso-motor.md`.
7. **Ferramentas** usadas (para refazer ou analisar outro vídeo): `ferramentas/` — `quadros.py` (mede todos os quadros),
   `planos.py` (agrega por plano), `estat.py` + `relatorio.py` (tabelas), `micro.py` (folha quadro a quadro de um trecho),
   `acha.py`/`bbox.py` (acha quando um texto entra), `ciclo.py` (frequência de um movimento), `visao_geral.py`; para os efeitos: `linhas.py` (8 quadros por evento),
   `grade.py` (folha de um trecho em qualquer fps/recorte), `serie.py` (curva de luz/cor por quadro), `fluxo.py` (velocidade
   do que se mexe), `vids.py` (caminhos dos vídeos).

## Principais descobertas
- **Câmera**: quase sempre em movimento; nos vídeos mais trabalhados ela **acelera e freia** dentro do plano (sino: 43 % em
  Serra Pelada) e planos longos são visitas **em etapas**; 11–19 % de mergulhos e 11–16 % de travellings longos.
- **Cortes**: ~97 % corte seco de 1 quadro; mergulho no preto só nos capítulos; fusão praticamente não existe.
- **Ritmo**: 5–12 planos por minuto (mediana 4–9 s).
- **Textos**: só fade (3–10 quadros); pergunta monta palavra por palavra com a voz e atravessa cortes; carimbos checam
  afirmações; um texto grande por vez.
- **Cenas**: muita gente fazendo coisas em série, mãos em close, mesa vista de cima, cortes de subsolo/objetos, números
  virando objetos, morte mostrada por ausência; elementos vivos (fogo que ferve, fumaça desfocada, chuva, partículas,
  borboleta, piscadas).
- **Efeitos**: tudo chapado (círculos, riscos, halos radiais); a vida vem do tempo — trocar a cada quadro (fogo, chuva,
  espuma) ou curvas medidas (flash 0,3 s, ciclo dia/noite 0,87 s, navio afunda em 6 s). Luz com halo é o efeito mais
  usado; hora muda dentro do plano; destruição e morte sempre por sugestão.
- **Lampião (o mais recente)**: corte mais rápido (11,4 planos/min) e câmera mais calma (8 % de mergulhos contra 17 %);
  15 carimbos EM DEBATE/FATO/MITO; perguntas-gancho repetidas na tela antes de cada resposta; infográfico que se monta
  num plano de 38 s; caixa de comentário na tela; única fusão longa dos 5 vídeos, no fecho.
