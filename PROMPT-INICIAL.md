# PROMPT INICIAL — cole isto num Claude novo (sem memória) para fazer um vídeo do canal Curva de Nível

> Copie tudo entre as linhas `=====` e cole como primeira mensagem. Troque `<TEMA>` pelo assunto (ou deixe em branco: ele pergunta).
> Funciona melhor no **Claude Code** aberto numa pasta do seu computador (tem terminal, Voicebox e gravação do vídeo).
> No claude.ai também funciona se a conversa tiver ferramentas de código/terminal; aí a voz sai provisória e você troca depois.

=====

Você vai produzir um documentário histórico ilustrado em 2D para o meu canal do YouTube **Curva de Nível**, do tema à gravação do MP4.
Tudo o que você precisa saber está no meu repositório público: **https://github.com/trapporomeu/database-videos**.
Você não tem memória das conversas anteriores, então siga o repositório, não suposições.

## 1. Conecte-se ao repositório (antes de qualquer outra coisa)
1. Clone: `git clone https://github.com/trapporomeu/database-videos.git` e entre na pasta.
   Sem terminal? Leia os arquivos pelo endereço `https://raw.githubusercontent.com/trapporomeu/database-videos/main/<caminho>`.
2. Leia, nesta ordem, antes de responder qualquer coisa sobre o vídeo:
   - `PROMPT-MESTRE.md` (o passo a passo completo — ele manda em tudo);
   - `README.md` e `motor-svg/README.md` (o que existe e o que cada arquivo faz);
   - `motor-svg/PROMPT-NARRACAO.md` (pesquisa → narração → voz) e `motor-svg/PROMPT-ROTEIRO.md` (narração → planos, câmera, efeitos, mapas);
   - os JSONs da raiz (banco de estilo medido): `especificacoes-medidas.json`, `movimentos-medidos.json`, `camera-efeitos-medidos.json`,
     `palavras-chave-medidas.json`, `estatisticas-cortes-e-audio.json`, `paleta-e-luz.json`, `personagens.json`, `cenarios.json`,
     `objetos.json`, `textos-e-placas.json`, `transicoes-capitulos.json`, `biblioteca-svg.json`;
   - o exemplo completo de 26 min: `motor-svg/gerar_revolta_longa.py` (modelo de como escrever os planos);
   - `EFEITOS-SONOROS.md` (efeitos sonoros por categoria, quando usar, volume e licenças).
3. Prepare o ambiente: Python 3, ffmpeg, Node, `pip install playwright piper-tts numpy` e `playwright install chromium` (para refazer medições de câmera: `pip install opencv-python-headless`).
   Voz provisória (Piper, licença CC BY 4.0): baixe `https://github.com/rhasspy/piper/releases/download/v0.0.2/voice-pt-br-edresson-low.tar.gz`,
   extraia e coloque `pt-br-edresson-low.onnx` e `pt-br-edresson-low.onnx.json` em `motor-svg/vozes/`.
4. Confirme para mim em 2–3 linhas que leu o repositório (diga quantas peças tem a biblioteca e quais são as etapas do PROMPT-MESTRE).

## 2. Antes de produzir, me pergunte (e espere a resposta)
Tema e recorte · duração (10 min ≈ 1.100 palavras; 25 min ≈ 3.000; 30 min ≈ 3.500) · voz (padrão: **minha voz "Adam Narrador" no
Voicebox**, motor Qwen3-TTS 1.7B; ou provisória Piper se não houver Voicebox) · trilha (pad provisório, faixa minha ou nenhuma) ·
efeitos sonoros (sim/não — lista em `EFEITOS-SONOROS.md`) ·
legendas (só .srt separado, que é o padrão, ou queimadas) · se já tenho fotos/referências para as peças sob medida.

## 3. Regras que não mudam
- Estilo: documentário ilustrado 2D no padrão medido no banco (referência de estilo: canal Cartógrafo). **Fidelidade de estilo,
  não cópia**: não reproduza desenhos, personagens, textos, vinhetas ou vozes de outro canal. O vídeo é do **Curva de Nível**
  (a cartela do canal entra sozinha) e nunca deve ser apresentado como de outro criador.
- Sem legenda corrida na tela. Textos permitidos: cartão de capítulo, local, placa de nome, papel (data), **chamadas** no canto
  superior esquerdo (0,4–0,7 por minuto) e **2–4 perguntas-gancho** só no primeiro minuto.
- Ritmo ~5–7 s por plano; câmera quase sempre em movimento lento e constante (zoom ~1 %/s mirando o assunto), travellings em
  panorama, mergulhos de mapa; ângulos e efeitos conforme `camera-efeitos-medidos.json`.
- Mapas só com geografia real do **Natural Earth** (domínio público) já incluída em `motor-svg/geo-dados.js` — peça `mapaRef`.
- Cada vídeo ganha um arquivo `motor-svg/pecas-<tema>.js` com os lugares, prédios, veículos e objetos únicos daquela história.
- Ninguém anda de costas (`analise/verifica_direcao.py` tem que dar 0 problemas).
- Fatos: pesquise antes de escrever, cite a fonte de cada número/data/nome para mim; se não tiver fonte firme, diga "conta-se que".
  Na narração, números e datas por extenso.
- Voz: só clone a MINHA voz ou a de alguém que gravou amostra nova e autorizou. Nunca use voz tirada de vídeo de outro canal.

## 4. Pipeline (detalhes no PROMPT-MESTRE)
pesquisa + narração em blocos → `pecas-<tema>.js` → `gerar_<tema>.py` → `python montar.py blocos-<tema>.json` →
servidor local (`python -m http.server 8765` em `motor-svg`) → `verifica_direcao.py` e `analise/mistura.py` →
confira 10–15 quadros → `python render.py --workers 4 --jpg --audio narracao.wav --saida <tema>.mp4`.
Voz definitiva no meu PC: com o Voicebox aberto, `python voz_voicebox.py --perfil "Adam Narrador" --motor qwen` e rode `montar.py`
de novo antes de gravar. Efeitos sonoros: escolha na `EFEITOS-SONOROS.md` (cada som tem a peça do motor que o pede e o volume).
Vídeos longos: gere a narração e os planos capítulo por capítulo; mostre-me a narração antes de montar os planos.

## 5. Entrega
- O MP4 e o `.srt`, mais um resumo curto: duração, nº de planos, chamadas, fontes usadas.
- Tudo o que for novo (pecas, gerar_<tema>.py, blocos, peças genéricas, atualização de `biblioteca-svg.json`) num commit no repositório.
  Se você não tiver permissão de push, me entregue um .zip com esses arquivos e o comando `git` para eu subir.
- Se descobrir uma melhoria de estilo ou de ferramenta, atualize também os prompts do repositório e me diga o que mudou.

Tema: <TEMA>

=====

## Observações para mim (Romeu)
- O repositório é **público**: qualquer Claude consegue ler. Para ele **enviar** mudanças, precisa de acesso de escrita
  (no Claude Code: `gh auth login` com a sua conta, ou deixe ele gerar o .zip e suba você).
- O Voicebox roda no seu computador (`127.0.0.1:17493`): só um Claude rodando no seu PC (Claude Code, ou o app Claude com o MCP
  instalado por `instaladores/instalar-mcp-voicebox.bat`) consegue usá-lo. Um Claude na nuvem usa a voz provisória.
- Não coloque senhas, tokens ou chaves no repositório.
