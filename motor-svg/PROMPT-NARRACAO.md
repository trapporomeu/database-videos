# Prompt: do tema à narração (documentário ilustrado — Curva de Nível)

Use depois das perguntas iniciais do `PROMPT-MESTRE.md` (tema, duração, voz, trilha…).

## Etapa 1 — pesquisa
- Pesquise antes de escrever: Fiocruz/Casa de Oswaldo Cruz, Arquivo Nacional, Hemeroteca Digital, artigos acadêmicos (SciELO, revistas
  universitárias), grandes jornais. Anote **fonte de cada número, data e nome**. Quando as fontes divergirem, use a oficial e diga
  "a estatística oficial registrou…"; quando a fonte disser "cerca de", diga "cerca de". Histórias sem fonte firme: "conta-se que…".
- Junte **detalhes concretos e curiosos** (o "canhão" que era um poste num carrinho de mão; o que Prata Preta levava no bolso).
  É isso que segura o espectador por 30 minutos.

## Etapa 2 — narração
Escreva a narração de um documentário ilustrado sobre **<TEMA>**, em português do Brasil.
- **Tamanho**: ~3.000 palavras ≈ 25 min de vídeo; ~3.500 ≈ 30 min (a voz provisória lê ~130 palavras/min, mais cartões e pausas).
  10 min ≈ 1.100 palavras.
- **Estrutura**:
  1. **Abertura (45–60 s)**: cena forte no meio da ação + **2 a 4 perguntas-gancho** que o vídeo vai responder
     ("Uma guerra por causa de uma vacina?"). Elas viram o texto `pergunta` na tela.
  2. **8 a 10 capítulos** numerados (I, II, III…) com título curto de 1–3 palavras. Cada capítulo = 2–4 min.
  3. **Epílogo**: o que veio depois + uma ideia que fecha o vídeo.
- **Plante e colha**: apresente um nome cedo ("guarde esse nome") e traga de volta mais tarde.
- **Tom**: explicativo, calmo, frases curtas, um fato por frase, verbos concretos. Fale com o espectador ("a gente precisa voltar alguns anos").
- Escreva números e datas **por extenso** (a voz sintética lê melhor). Na tela os números aparecem em algarismos.
- **Palavras-chave** (`chamada`, canto superior esquerdo): marque ~15 viradas de tema num vídeo de 27 min (0,4–0,7 por minuto,
  proporção medida no Cartógrafo) — um apelido, um número, um conceito ("O CANHÃO DE MENTIRA", "300 RÉIS POR RATO").
- Entregue em **blocos de 1 a 3 frases** (≈ 25–45 palavras). Para cada bloco diga o que aparece na tela: lugar, pessoas, ação,
  enquadramento (aberto/médio/próximo/detalhe), se é mapa real (países/estados/rota), gráfico, documento, retrato com placa de nome.
- Liste no fim as **peças sob medida** que o tema pede (prédios, veículos, uniformes, objetos únicos) → viram `pecas-<tema>.js`.

## Etapa 3 — blocos → arquivo de blocos
Siga o `PROMPT-ROTEIRO.md` e use `gerar_revolta_longa.py` como modelo. Cada bloco: `texto` + `planos` (1–4, peso `p`).
Opcional no bloco: `cartao:{num,titulo}`, `local:{titulo,sub}`. No plano: `placa`, `papel`, `local`, `chamada`, `pergunta`, `transicao`, `cam`.

## Etapa 4 — montar e gravar
```bash
python gerar_<tema>.py                              # escreve blocos-<tema>.json
python montar.py blocos-<tema>.json                 # voz provisória (Piper), tempos, roteiro.json, narracao.wav, legendas.srt, narracao.txt
python analise/verifica_direcao.py roteiro          # ninguém anda de costas (precisa do servidor: python -m http.server 8765)
python analise/mistura.py roteiro.json              # mistura de cenas e contagem de chamadas
python render.py --workers 4 --jpg --audio narracao.wav --saida video.mp4
```
**Voz definitiva — Voicebox (grátis, roda no seu computador)**

*Instalação (uma vez):* Voicebox 0.6.1 do site oficial (voicebox.sh) já instalado em `C:\Program Files\Voicebox`. Para o Claude Code
usar o Voicebox, rode `instaladores\instalar-mcp-voicebox.bat` (faz o `claude mcp add voicebox --transport http --url
http://127.0.0.1:17493/mcp --header "X-Voicebox-Client-Id: claude-code"` e, se você quiser, adiciona no app Claude para desktop).
Em Configurações › GPU, ative a placa NVIDIA (sem isso roda só no processador, bem mais lento). Só serve para RTX 20 em diante:
GTX 10xx (como a GTX 1060 do PC do Romeu) dá "sm_61 is not compatible" no log, então fica no processador (~11× o tempo real com
Qwen 1.7B: 25 min de narração ≈ 4–5 h; gere por capítulo com `--de/--ate` ou deixe rodando à noite). Se o servidor aparecer "Offline",
feche TODAS as janelas do Voicebox e abra uma só (duas janelas brigam pela porta 17493).

*Computador novo:* se não houver Voicebox, instale do site oficial, baixe Qwen3-TTS 1.7B, Kokoro 82M, Whisper e (com NVIDIA) a
aceleração CUDA, e importe o perfil em Vozes › Importar voz com o `profile-adam-narrador.voicebox.zip` que o Romeu fornece (passo 4 do `PROMPT-INICIAL.md`).
O zip nunca vai para o repositório.

*Perfil padrão do canal:* **"Adam Narrador"** (voz do Romeu), motor `qwen` (Qwen3-TTS 1.7B), idioma pt:
`python voz_voicebox.py --perfil "Adam Narrador" --motor qwen`.

*Voz (regra do canal):* só clonar a SUA voz ou a de alguém que gravou uma amostra nova para isso e autorizou por escrito.
Nunca clonar voz tirada de vídeo de outro canal ou narrador (nem do Cartógrafo). Alternativas sem clonagem: vozes integradas
(Kokoro: Dora, Alex, Santa em português; Qwen CustomVoice com instrução de estilo, ex.: "narrador de documentário, calmo, grave").

*Criar o perfil (clonagem):* Criar Voz › Clonar de áudio › Enviar (10–30 s, sem música, sem eco) › **Texto de Referência** com
exatamente o que é falado, EM PORTUGUÊS. O botão Transcrever pode devolver o texto traduzido para inglês: confira e corrija sempre.
Idioma do perfil: Portuguese. Motor recomendado: Qwen3-TTS 1.7B (melhor para clonagem); semente fixa.

*Gerar a narração do vídeo:* na pasta `motor-svg`, com o Voicebox aberto:
`python voz_voicebox.py --listar` → `python voz_voicebox.py --perfil "<nome do perfil>" --motor qwen` (gera `narracao/b001.wav`,
`b002.wav`… e pula os prontos; `--de 10 --ate 20 --refazer` refaz só um trecho). Ouça 3–4 blocos espalhados antes de seguir.
Depois rode `montar.py` de novo: os tempos dos planos se ajustam ao áudio novo. Depois grave.
No Claude Code com o MCP instalado, a ferramenta `voicebox_speak` serve para testar frases soltas; para o vídeo inteiro use o script
(mesmo perfil, motor e semente em todos os blocos).

**Outra voz (ElevenLabs etc.):** gere cada linha de `narracao.txt` com a mesma voz e salve como `narracao/b001.mp3`, `b002.mp3`…
A voz provisória fica guardada em `_tts/` pelo texto de cada bloco: mudar a ordem dos blocos não troca as falas.
