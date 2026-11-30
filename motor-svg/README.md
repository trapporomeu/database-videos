# Motor SVG v8 — documentário ilustrado 2D (1920×1080)

- `index.html` — player (`?render` para gravar; `&r=roteiro-demo` para trocar de roteiro)
- `catalogo.html` — **catálogo animado de todas as peças e movimentos** (abra no navegador)
- `biblioteca.js` (pessoa, multidão, cidade/porto/interior…) + `extensoes.js` (veículos, construções, natureza, objetos, infográficos, mapas, fundos novos)
- `motor.js` — câmera, transições, textos e todas as animações por tempo (determinístico)
- `roteiro.json` (A Revolta da Vacina) e `roteiro-demo.json` (demonstração dos movimentos) — rode `python json_para_js.py` após editar
- `render.py` — `python render.py --workers 4 --jpg [--roteiro roteiro-demo] [--audio narracao.mp3]`
- `PROMPT-ROTEIRO.md` — como escrever planos (inclui a lista completa de peças)
- `thumbnail.py` + `thumbnail.html` + `PROMPT-THUMBNAIL.md` — thumbnails 1280×720 (3 variantes + mosaico) a partir de `thumb-<tema>.json`;
  fonte Bricolage Grotesque 800 (variável) em `fontes/` (licença OFL em `fontes/BRICOLAGE-OFL.txt`); pessoa ganhou `expressao` (susto, raiva, triste, grito, sorriso)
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

## v7 — vídeo longo, mapas reais, atuação, profundidade, chamadas
- **Comece por `PROMPT-MESTRE.md`**: liga banco de estilo (JSONs do repositório), site SVG, prompts e ferramentas, com as perguntas iniciais.
- `gerar_revolta_longa.py` → `blocos-revolta-longa.json` → **A Revolta da Vacina, 26 min** (113 blocos, 231 planos, 9 capítulos). `roteiro.json` agora é esta versão; a de 10 min está em `blocos-revolta.json`/`_v10/`.
- `geo-dados.js` + `extensoes4.js`: **`mapaReal`** (contornos reais Natural Earth, domínio público: 242 países, 27 UFs, 462 rios; rotas que se desenham, marcadores, estilos escuro/claro/papel).
- **Chamadas** (`chamada`, canto superior esquerdo, 0,4–0,7/min) e **perguntas-gancho** (`pergunta`, palavra por palavra, 2–4 no 1º minuto) — proporção medida, ver `palavras-chave-medidas.json` no banco.
- **Atuação**: joelho que dobra no passo e na corrida; `conversa` (duas pessoas à mesa), `banco`, `mesaBar`; animações `olhar`, `concordar`.
- **Profundidade**: `frente` (primeiro plano escuro: arbustos, folhas, poste, multidão), `camada` com paralaxe (`prof`), câmera que acompanha (`cam.seguir`).
- **Noites** mais claras (fundo `noite` 22 % + tom ≤ 0,35).
- **Peças sob medida** por vídeo: `pecas-revolta.js` (Palácio do Catete, Escola Militar da Praia Vermelha, Avenida Central, Largo de São Francisco). Genéricas novas: `predioEcletico`, `igrejaBarroca`, `quiosque`, `bondeBurro`, `tilburi`, `barras` (gráfico que cresce).
- `analise/mistura.py`: confere a mistura de cenas (27 % do tempo em exteriores de dia, medido) e conta chamadas/perguntas.
- `montar.py`: cache da voz pelo texto do bloco; trilha e ducking rápidos para 30 min (antes travava).

## v8 — câmera, ângulos e efeitos medidos; Voicebox
- `camera-efeitos-medidos.json` (no banco): câmera medida em 1003 planos — quase sempre em movimento, zoom lento de ~1 %/s em
  **velocidade constante**, mira no assunto, 10 % travellings em panorama, 14 % mergulhos grandes; ângulos e efeitos observados.
- `motor.js`: câmera linear (sem acelerar/frear), zoom geométrico, `cam.alvo` (ponto fixo do zoom), `centralizar`, `tremor`,
  planos mais largos que a tela (`largura`); animações `tween`, `cair`, `pulsar`, `alternar`, `faisca`.
- `extensoes5.js`: `chuva2`, `fogo2`, `explosao`, `fumacaCanhao`, `halo`, `sirene`, `coneLuz`, `vinheta`, `plateia`, `panorama`, `mapaRef`.
- `voz_voicebox.py`: gera a narração inteira no Voicebox local (perfil, motor e semente fixos) em `narracao/bNNN.wav`.
- `analise/camera_planos.py` e `analise/camera_resumo.py`: refazem a medição de câmera em qualquer vídeo de referência.
