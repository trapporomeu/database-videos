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
      - **aceleração NVIDIA (CUDA)** em Configurações › GPU — **só se eu disser que sim** (pergunta geral da seção 2; ~3 GB). Se depois disso o servidor mostrar
        "Server startup failed", renomeie `%APPDATA%\sh.voicebox.app\backends\cuda` para `cuda-quebrado`, reabra e baixe de novo
        (ou atualize o driver NVIDIA); sem placa, fica no processador.
        **Placas GTX 10xx ou mais antigas (ex.: a GTX 1060 do Romeu) não funcionam**: o log diz "sm_61 is not compatible" (o pacote só
        aceita sm_75+, RTX 20 em diante). Nesse caso não baixe o CUDA: use Configurações › GPU › Mudar para CPU. No processador, o
        Qwen 1.7B leva ~5 min para 26 s de fala (~11× o tempo real): gere a narração por capítulo ou deixe rodando enquanto faz os planos.
   d. **Pergunte qual voz usar** (logo depois de instalar/encontrar o Voicebox; é uma pergunta geral, veja a seção 2), com 3 opções:
      1. **Uma voz padrão do Voicebox** — liste as vozes prontas em português que existirem (ex.: Kokoro Dora, Alex, Santa) e eu escolho;
      2. **Vou criar ainda — não gere a voz** — faça todo o resto (narração escrita, planos, montagem com a voz provisória Piper só para os
         tempos) e pare antes da narração final; me avise que falta a voz;
      3. **Digitar qual voz usar** — eu digito o nome de um perfil que já existe no Voicebox (confira em `GET http://127.0.0.1:17493/profiles`).
      Não importe nenhum arquivo de voz por conta própria.
   e. **Teste:** gere uma frase curta com a voz escolhida e me mande para eu ouvir antes de narrar o vídeo inteiro. A narração completa sai
      com `motor-svg\gerar-voz.bat` (duplo clique, Voicebox aberto; usa `voz_voicebox.ps1`, sem Python; log em `voz-log.txt`). Para outra
      voz, rode `voz_voicebox.ps1 -Perfil "<nome>"`. Transcreva alguns trechos prontos para conferir se a fala bate com o texto.
5. Confirme para mim em 2–3 linhas que leu o repositório (diga quantas peças tem a biblioteca e quais são as etapas do PROMPT-MESTRE)
   e como ficou o Voicebox (achou, instalou, modelos, qual voz vai usar).

## 2. Perguntas e memória (antes de produzir; espere as respostas)
- **O que você não souber, pergunte.** Não adivinhe. Use perguntas de múltipla escolha quando der (sempre com espaço para eu digitar).
- **Consulte a memória antes de perguntar**: a memória do Claude desta conta (ou, se você não tiver memória, o arquivo local
  `respostas-do-romeu.md` na raiz da pasta — ele está no `.gitignore` e não vai para o GitHub). Só pergunte o que não estiver salvo
  ou o que estiver marcado "perguntar de novo".
- **Guarde cada resposta assim que receber:**
  - resposta **geral** (vale para todos os vídeos — ex.: "não instale o CUDA", "use a voz X") → guarde como regra fixa e não pergunte mais;
  - resposta **específica de um vídeo** (ex.: tema, duração, algo só deste vídeo) → guarde também, com o nome do vídeo e a observação
    **"vale só para este vídeo — pergunte de novo no próximo"**.
- **Primeira vez** (memória vazia): faça todas as perguntas abaixo. **Nas próximas**, só as do vídeo e as gerais que ainda faltarem.

**Perguntas gerais (uma vez só):** qual voz usar (as 3 opções do passo 1.4.d) · instalar a aceleração NVIDIA (CUDA) ou ficar no
processador · trilha padrão (pad provisório, faixa minha ou nenhuma) · efeitos sonoros (sim/não — lista em `EFEITOS-SONOROS.md`) · arte da thumbnail (por IA no
ElevenLabs, gasta créditos — o Romeu já escolheu esta — ou com as peças do motor).

**Perguntas de cada vídeo:** tema e recorte · duração (≈ 139 palavras por minuto de vídeo com a voz no ritmo padrão 0,95, ~175 palavras/min de fala — `"ritmo"` no blocos, ver PROMPT-NARRACAO) ·
se tenho fotos/referências para as peças sob medida · se há algo especial só neste vídeo.

Não pergunte sobre legenda: **nunca há legenda na tela** (só as chamadas de palavra-chave de vez em quando e as perguntas da abertura);
o `.srt` sai sempre como arquivo separado.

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
- **Nenhuma cena parada nem repetida**: toda cena tem uma ação visível, gente fazendo coisas, cobertura em geral → médio → close,
  números que se transformam; `analise/vida.py` tem que passar (regras e metas na seção 0 do `PROMPT-ROTEIRO.md`).
- Fatos: pesquise antes de escrever, cite a fonte de cada número/data/nome para mim; se não tiver fonte firme, diga "conta-se que".
  Na narração, números e datas por extenso.
- Voz: só clone a MINHA voz ou a de alguém que gravou amostra nova e autorizou. Nunca use voz tirada de vídeo de outro canal.

## 4. Pipeline (detalhes no PROMPT-MESTRE)
pesquisa + narração em blocos → `pecas-<tema>.js` → `gerar_<tema>.py` → `python montar.py blocos-<tema>.json` →
`thumb-<tema>.json` (arte por IA no ElevenLabs + título, ou peças do motor; ver PROMPT-THUMBNAIL) →
`python thumbnail.py thumb-<tema>.json` (3 thumbnails + mosaico) →
servidor local (`python -m http.server 8765` em `motor-svg`) → `verifica_direcao.py`, `analise/vida.py` e `analise/mistura.py` →
confira 10–15 quadros → `python render.py --workers 4 --jpg --audio narracao.wav --saida <tema>.mp4`.
Voz definitiva no meu PC (só se a resposta sobre a voz não for "não gere"): copie `narracao.txt` para `motor-svg`, dê duplo clique
em `gerar-voz.bat` com o Voicebox aberto (ou `voz_voicebox.ps1 -Perfil "<voz escolhida>"`), os áudios saem em `motor-svg/narracao/`; rode `montar.py`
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
- O Voicebox roda no seu computador (`127.0.0.1:17493`): só um Claude rodando no seu PC (Claude Code, ou o app Claude com o MCP
  instalado por `instaladores/instalar-mcp-voicebox.bat`) consegue usá-lo. Um Claude na nuvem usa a voz provisória.
- Não coloque senhas, tokens ou chaves no repositório.
