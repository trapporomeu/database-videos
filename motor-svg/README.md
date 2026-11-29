# Motor SVG v5 — documentário ilustrado 2D (1920×1080)

- `index.html` — player (`?render` para gravar; `&r=roteiro-demo` para trocar de roteiro)
- `catalogo.html` — **catálogo animado de todas as peças e movimentos** (abra no navegador)
- `biblioteca.js` (pessoa, multidão, cidade/porto/interior…) + `extensoes.js` (veículos, construções, natureza, objetos, infográficos, mapas, fundos novos)
- `motor.js` — câmera, transições, textos e todas as animações por tempo (determinístico)
- `roteiro.json` (A Revolta da Vacina) e `roteiro-demo.json` (demonstração dos movimentos) — rode `python json_para_js.py` após editar
- `render.py` — `python render.py --workers 4 --jpg [--roteiro roteiro-demo] [--audio narracao.mp3]`
- `PROMPT-ROTEIRO.md` — como escrever planos (inclui a lista completa de peças)
- `analise/` — scripts de medição e relatório (cor, luz, câmera, céu)

## Movimento (v4) — medido nos vídeos de referência
Passo 0,63 s (ciclo 1,26 s), pernas ±19°, cabeça sobe/desce 1,2 % da altura uma vez por passo, braços quase parados (±9°),
velocidade 0,3 × altura por segundo; correr: ciclo 0,62 s, pernas ±40°, braços dobrados. Detalhes em `database-videos/movimentos-medidos.json`.

## v5 — correção de direção
Quem anda ou se move agora sempre olha para onde vai (pessoas, veículos, cavalo, canoa, carroça), e quem anda usa a velocidade medida para os pés não "patinarem". Verificação automática: `python analise/verifica_direcao.py [roteiro]`.
