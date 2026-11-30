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
**Voz definitiva — Voicebox (grátis, roda no seu computador):**
1. Abra o Voicebox e crie um perfil: **Clonar de áudio** com 10–30 s da SUA voz (ou de alguém que autorizou), com o texto exato no
   campo "Texto de Referência", idioma Portuguese; ou **Voz integrada** (Kokoro: Dora, Alex, Santa falam português).
   Nunca clone a voz de outro narrador ou canal.
2. Em Configurações › GPU, ative a aceleração da placa NVIDIA (sem isso ele roda só no processador, bem mais lento).
3. Na pasta `motor-svg`, com o Voicebox aberto: `python voz_voicebox.py --listar` e depois
   `python voz_voicebox.py --perfil "Curva de Nível" --motor qwen` (gera `narracao/b001.wav`, `b002.wav`… e pula os prontos).
4. Rode `montar.py` de novo: os tempos dos planos se ajustam ao áudio novo. Depois grave.
Para teste rápido no Claude Code: `claude mcp add voicebox --transport http --url http://127.0.0.1:17493/mcp --header "X-Voicebox-Client-Id: claude-code"`
dá a ferramenta `voicebox_speak`. Para gerar o vídeo inteiro use o script (mesmo perfil, motor e semente em todos os blocos).

**Outra voz (ElevenLabs etc.):** gere cada linha de `narracao.txt` com a mesma voz e salve como `narracao/b001.mp3`, `b002.mp3`…
A voz provisória fica guardada em `_tts/` pelo texto de cada bloco: mudar a ordem dos blocos não troca as falas.
