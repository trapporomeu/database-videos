# Motor SVG v6 — documentário ilustrado 2D (1920×1080)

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

## v6 — vídeo completo
- `blocos-revolta.json` + `gerar_revolta.py`: o vídeo **A Revolta da Vacina** (≈10 min, 61 blocos de narração, 106 planos).
- `montar.py`: narração → tempos dos planos → `roteiro.json`, `narracao.wav` (com trilha ambiente gerada e loudness −14 LUFS), `legendas.srt`.
  Voz provisória: Piper (pt-BR, licença CC BY 4.0, em `vozes/`). Para a voz final, salve os áudios em `narracao/b001.mp3…` e rode de novo.
- `extensoes2.js` / `extensoes3.js`: peças de revolta urbana, saúde pública, poder, mapas do Brasil, mata, plantação, escritório.
- `PROMPT-NARRACAO.md`: do tema à narração, aos blocos e ao vídeo.
- `roteiro-curto.json`: a versão curta anterior.

## Voz provisória
Baixe `voice-pt-br-edresson-low.tar.gz` em https://github.com/rhasspy/piper/releases/tag/v0.0.2 e extraia em `vozes/` (pip install piper-tts soundfile).
