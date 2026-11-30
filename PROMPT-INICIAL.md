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
   - `motor-svg/PROMPT-NARRACAO.md` (pesquisa → narração → voz), `motor-svg/PROMPT-ROTEIRO.md` (narração → planos, câmera, efeitos, mapas)
     e `motor-svg/PROMPT-THUMBNAIL.md` (thumbnail e títulos);
   - os JSONs da raiz (banco de estilo medido): `especificacoes-medidas.json`, `movimentos-medidos.json`, `camera-efeitos-medidos.json`,
     `palavras-chave-medidas.json`, `estatisticas-cortes-e-audio.json`, `paleta-e-luz.json`, `personagens.json`, `cenarios.json`,
     `objetos.json`, `textos-e-placas.json`, `transicoes-capitulos.json`, `biblioteca-svg.json`,
     `estrutura-narrativa-medida.json` (molde da narração: abertura, perguntas, capítulos, fecho), `thumbnails-referencia.json`
     (as thumbnails da referência: links, medidas do texto, composições), `fogo-medido.json` (como é o fogo) e
     `fontes-e-tipografia.json` (fontes de cada texto);
   - o exemplo completo de 26 min: `motor-svg/gerar_revolta_longa.py` (modelo de como escrever os planos);
   - `EFEITOS-SONOROS.md` (efeitos sonoros por categoria, quando usar, volume e licenças).
3. Prepare o ambiente: Python 3, ffmpeg, Node, `pip install playwright piper-tts numpy` e `playwright install chromium` (para refazer medições de câmera: `pip install opencv-python-headless`).
   Voz provisória (Piper, licença CC BY 4.0): baixe `https://github.com/rhasspy/piper/releases/download/v0.0.2/voice-pt-br-edresson-low.tar.gz`,
   extraia e coloque `pt-br-edresson-low.onnx` e `pt-br-edresson-low.onnx.json` em `motor-svg/vozes/`.
4. **Voicebox (a voz do canal).** Só se você estiver rodando no meu computador (Windows, Claude Code ou app Claude com controle do
   computador). Um Claude na nuvem pula este passo e usa a voz provisória.
   a. **Procure o Voicebox:** existe `C:\Program Files\Voicebox\` (ou `%LOCALAPPDATA%\Programs\Voicebox\`)? Se ele já estiver aberto,
      `curl http://127.0.0.1:17493/health` responde. Se já estiver instalado e aberto, use essa janela: **nunca abra uma segunda janela
      do Voicebox** (duas brigam pela porta 17493 e quebram downloads em andamento). Se estiver fechado, peça para eu abrir.
   b. **Se não encontrar, instale:** baixe o instalador para Windows **só do site oficial `https://voicebox.sh`** (versão 0.6.1 ou mais
      nova), me diga o nome e o tamanho do arquivo e espere meu "ok" antes de rodar. Depois rode `instaladores\instalar-mcp-voicebox.bat`
      (liga o MCP do Voicebox ao Claude).
   c. **Baixe os mesmos modelos de IA do meu PC** (Configurações › Modelos, ou pela API do servidor; não feche o Voicebox até cada um
      chegar a 100 %):
      - **Qwen3-TTS 1.7B** — o motor da minha voz clonada (obrigatório);
      - **Kokoro 82M** — vozes prontas em português (Dora, Alex, Santa), reserva sem clonagem;
      - **Whisper** (transcrição) — usado pelo botão Transcrever;
      - **aceleração NVIDIA (CUDA)** em Configurações › GPU, se o PC tiver placa NVIDIA (~3 GB). Se depois disso o servidor mostrar
        "Server startup failed", renomeie `%APPDATA%\sh.voicebox.app\backends\cuda` para `cuda-quebrado`, reabra e baixe de novo
        (ou atualize o driver NVIDIA); sem placa, fica no processador.
        **Placas GTX 10xx ou mais antigas (ex.: a GTX 1060 do Romeu) não funcionam**: o log diz "sm_61 is not compatible" (o pacote só
        aceita sm_75+, RTX 20 em diante). Nesse caso não baixe o CUDA: use Configurações › GPU › Mudar para CPU. No processador, o
        Qwen 1.7B leva ~5 min para 26 s de fala (~11× o tempo real): gere a narração por capítulo ou deixe rodando enquanto faz os planos.
   d. **Importe a minha voz:** se `GET http://127.0.0.1:17493/profiles` não listar **"Adam Narrador"**, me peça o arquivo
      **`profile-adam-narrador.voicebox.zip`** (fica no meu PC em `database-videos\vozes\`; se não estiver lá, eu te passo. Ele NÃO vai para o repositório público). Importe pela API se o servidor tiver rota de importação
      (veja `http://127.0.0.1:17493/docs`); senão, no Voicebox, clique em **Vozes › Importar voz** e escolha o zip. Sem controle do
      computador, me diga exatamente onde clicar. Confira: idioma Portuguese, motor Qwen3-TTS 1.7B.
   e. **Teste:** gere uma frase curta com o perfil "Adam Narrador" (`voicebox_speak` ou `python motor-svg/voz_voicebox.py`) e me mande
      para eu ouvir antes de narrar o vídeo inteiro.
5. Confirme para mim em 2–3 linhas que leu o repositório (diga quantas peças tem a biblioteca e quais são as etapas do PROMPT-MESTRE)
   e como ficou o Voicebox (achou, instalou, modelos, perfil importado ou não).

## 2. Antes de produzir, me pergunte (e espere a resposta)
Tema e recorte · duração (com a voz Adam Narrador: 10 min ≈ 1.550 palavras; 25 min ≈ 3.900; 30 min ≈ 4.600) · voz (padrão: **minha voz "Adam Narrador" no
Voicebox**, motor Qwen3-TTS 1.7B; ou provisória Piper se não houver Voicebox) · trilha (pad provisório, faixa minha ou nenhuma) ·
efeitos sonoros (sim/não — lista em `EFEITOS-SONOROS.md`) ·
legendas (só .srt separado, que é o padrão, ou queimadas) · se já tenho fotos/referências para as peças sob medida.

## 3. Regras que não mudam
- Estilo: documentário ilustrado 2D no padrão medido no banco (referência de estilo: canal Cartógrafo). **Fidelidade de estilo,
  não cópia**: não reproduza desenhos, personagens, textos, vinhetas ou vozes de outro canal. O vídeo é do **Curva de Nível**
  (a cartela do canal entra sozinha) e nunca deve ser apresentado como de outro criador.
- Sem legenda corrida na tela. Textos permitidos: cartão de capítulo, local, placa de nome, papel (data), **chamadas** no canto
  superior esquerdo (0,4–0,7 por minuto) e **4–5 perguntas-gancho** só no primeiro minuto.
- Narração no molde medido da referência (`estrutura-narrativa-medida.json`): abertura fria, perguntas, promessa + arco, 9–15 capítulos
  de ~2–3 min que terminam em gancho, capítulo "hoje", fecho espelhado e pedidos (as frases de fórmula de abertura e fecho podem ser usadas).
- Ritmo ~5–7 s por plano; câmera quase sempre em movimento lento e constante (zoom ~1 %/s mirando o assunto), travellings em
  panorama, mergulhos de mapa; ângulos e efeitos conforme `camera-efeitos-medidos.json`.
- Fonte dos títulos: **Bricolage Grotesque 800** (já no motor) nas chamadas, perguntas e thumbnails; cartões de capítulo em Fraunces;
  nomes nos rodapés em Barlow Condensed. Não troque as fontes.
- Fogo só com as peças `fogo`, `fogo2` (fileira sobre toras) e `fogueira`, no padrão medido em `fogo-medido.json`.
- Mapas só com geografia real do **Natural Earth** (domínio público) já incluída em `motor-svg/geo-dados.js` — peça `mapaRef`.
- Cada vídeo ganha um arquivo `motor-svg/pecas-<tema>.js` com os lugares, prédios, veículos e objetos únicos daquela história.
- Ninguém anda de costas (`analise/verifica_direcao.py` tem que dar 0 problemas).
- Fatos: pesquise antes de escrever, cite a fonte de cada número/data/nome para mim; se não tiver fonte firme, diga "conta-se que".
  Na narração, números e datas por extenso.
- Voz: só clone a MINHA voz ou a de alguém que gravou amostra nova e autorizou. Nunca use voz tirada de vídeo de outro canal.

## 4. Pipeline (detalhes no PROMPT-MESTRE)
pesquisa + narração em blocos → `pecas-<tema>.js` → `gerar_<tema>.py` → `python montar.py blocos-<tema>.json` →
`thumb-<tema>.json` → `python thumbnail.py thumb-<tema>.json` (3 thumbnails + mosaico) →
servidor local (`python -m http.server 8765` em `motor-svg`) → `verifica_direcao.py` e `analise/mistura.py` →
confira 10–15 quadros → `python render.py --workers 4 --jpg --audio narracao.wav --saida <tema>.mp4`.
Voz definitiva no meu PC: com o Voicebox aberto, `python voz_voicebox.py --perfil "Adam Narrador" --motor qwen` e rode `montar.py`
de novo antes de gravar. Efeitos sonoros: escolha na `EFEITOS-SONOROS.md` (cada som tem a peça do motor que o pede e o volume).
Vídeos longos: gere a narração e os planos capítulo por capítulo; mostre-me a narração antes de montar os planos.

## 5. Entrega
- O MP4 e o `.srt`, as **3 thumbnails** (1280×720) com o mosaico, **3 opções de título**, e um resumo curto: duração, nº de planos,
  chamadas, fontes usadas.
- Tudo o que for novo (pecas, gerar_<tema>.py, blocos, thumb-<tema>.json, peças genéricas, atualização de `biblioteca-svg.json`) num commit no repositório.
  Se você não tiver permissão de push, me entregue um .zip com esses arquivos e o comando `git` para eu subir.
- Se descobrir uma melhoria de estilo ou de ferramenta, atualize também os prompts do repositório e me diga o que mudou.

Tema: <TEMA>

=====

## Observações para mim (Romeu)
- O repositório é **público**: qualquer Claude consegue ler. Para ele **enviar** mudanças, precisa de acesso de escrita
  (no Claude Code: `gh auth login` com a sua conta, ou deixe ele gerar o .zip e suba você).
- **`profile-adam-narrador.voicebox.zip`** (sua voz exportada do Voicebox) é seu: fica em `database-videos\vozes\` (o Git ignora arquivos .zip, então não sobe), e só entregue a um Claude
  rodando no seu PC. Quem tiver o zip consegue falar com a sua voz.
- O Voicebox roda no seu computador (`127.0.0.1:17493`): só um Claude rodando no seu PC (Claude Code, ou o app Claude com o MCP
  instalado por `instaladores/instalar-mcp-voicebox.bat`) consegue usá-lo. Um Claude na nuvem usa a voz provisória.
- Não coloque senhas, tokens ou chaves no repositório.
