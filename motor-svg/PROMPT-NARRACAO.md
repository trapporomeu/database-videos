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
- **Tamanho** (medido na referência: 133 palavras por minuto de vídeo, voz em ~90 % do tempo; 3.500–4.450 palavras em 26–33 min).
  **Velocidade da fala** (medido por detecção de voz nos 4 vídeos): o narrador da referência fala **149–162 palavras/min**
  contando só o tempo em que fala; as pausas entre frases têm mediana 0,4 s. A voz **Adam Narrador** do Voicebox saiu a
  **184 palavras/min** (rápida demais; as pausas já eram do tamanho certo). Por isso o `montar.py` desacelera a voz pronta sem
  mudar o tom: ponha `"ritmo": 0.95` no `blocos-<tema>.json` (ou `--ritmo 0.95`). **Padrão do canal: 0,95** (≈ 175 palavras/min, escolhido por ouvido em 01/12/2026; 0,85 ficou lento demais). 0,85 ≈ 156; 0,90 ≈ 166.
  Com outra voz, meça no capítulo I (palavras ÷ minutos de fala) e escolha o ritmo que deixe em ~175. Com 0,95, conte ~139 palavras por minuto de vídeo (Revolta v2: 3.405 palavras = 24,5 min).
  **Voz desigual entre blocos** (Voicebox gera cada bloco de um jeito): medido na Revolta v2, a velocidade variava de 4,5 a
  9,9 sílabas/s entre blocos. O `montar.py` **nivela sozinho** (padrão ligado), do jeito limpo: iguala a velocidade de cada
  bloco à mediana do vídeo **sem limite prático** (trava 0,6x–1,7x só contra medição errada; até 1,59x soou natural com o atempo), numa passada só junto com o ritmo, e deixa cada bloco em -18 LUFS. Nada de
  nivelador dinâmico, compressor ou portão de ruído: a 1ª versão usava isso e a voz ficou "estranha, não limpa".
  Não precisa gerar de novo bloco rápido ou lento: o `montar.py` iguala. Para gerar mais uniforme mesmo assim: mesma amostra de voz e mesma semente (seed) em todos os blocos, blocos de 1–3 frases, sem bloco de uma
  palavra só. Esticar com `"esticar": "atempo"` (padrão: soou mais limpo na comparação de 01/12/2026) ou `"rubberband"`. Desligar: `"nivelar": false`.
  Conte **~133 palavras por minuto de vídeo** (como a referência): 10 min ≈ 1.330 · 25 min ≈ 3.300 · 30 min ≈ 4.000.
  Gere o capítulo I com a voz, meça a duração e ajuste o resto.
- **Estrutura** (molde medido nos 4 vídeos de referência — detalhes e números em `estrutura-narrativa-medida.json`):
  1. **Abertura fria (0:00–0:25, 4–6 frases curtas)**: jogue o espectador no meio da história. Comece por lugar + data secos, por
     um elo com o cotidiano (um nome de rua, um objeto que todo mundo conhece), por um paradoxo ou por uma imagem sensorial.
     Dê a escala com número e incerteza honesta ("oitenta mil, talvez cem mil") e um contraste antes/depois.
  2. **4–5 perguntas-gancho (0:25–1:00)**, cada uma respondida no vídeo, de tipos diferentes: *quem?* (uma pessoa pouco conhecida),
     *como?* (um detalhe absurdo), *é verdade que…?* (um mito de escola), *quanto/quantos?* (custo, mortos, toneladas),
     *o que isso tem a ver com…?* (ligação com um fato maior ou com hoje). A última aponta para o fim ou para o presente.
     Elas viram o texto `pergunta` na tela. Se uma resposta for incerta, avise que ela ainda está em debate.
  3. **Promessa + arco (10–15 s)**: prometa as respostas com um bordão do Curva de Nível (abaixo) e resuma o percurso em uma
     linha "do/da [imagem inicial] ao/à [imagem final]". Essa linha volta igual no fim.
  4. **Capítulo I (entra ~1:05–1:20)**: título "LUGAR, ANO"; primeira frase "Lugar, data."; comece numa cena pequena e concreta
     (um trabalhador, um navio, um ferro-velho), não no personagem famoso.
  5. **Capítulos II em diante: 9 a 15 no total, ~2–3 min cada** (média medida 2,4 min). Títulos de 1–3 palavras: número com
     unidade ("60 KG", "100 ÔNIBUS", "300 ANOS"), apelido ou cargo ("O MAJOR"), lugar/objeto-símbolo ("O ESTÁDIO"), pergunta
     curta ("QUEM FICOU?"). **Todo capítulo termina com gancho**: uma pergunta ou frase-teaser que o título seguinte responde
     ("Quem chega para mandar não é engenheiro. É um major…" → "O MAJOR").
  6. **Respostas**: ao responder uma pergunta-gancho, repita-a quase igual ("Afinal, …?") e responda com número e comparação
     (ex.: "valeu pouco mais de um por cento da dívida").
  7. **Mito × fato (1–2 por vídeo)**: "muita gente aprendeu que…" → o que as fontes mostram, com as versões divergentes e seus
     números (oficial × imprensa × associações). **Digressão comparativa (0–1)**: um capítulo que salta no tempo para comparar.
  8. **Vozes**: citações curtas de testemunhas e personagens reais tiradas das fontes ("ele diria depois: …").
  9. **Pedidos no meio (1–3, por volta de 25 %, 50 % e 80 %)**: ao tocar numa história paralela, diga que ela daria um vídeo
     inteiro e peça para comentar; ou uma linha pessoal ("se a sua família morava lá…").
  10. **Capítulo "hoje" (últimos 2–3 min)**: como está o lugar, o que sobrou, o destino de cada personagem, um fato recente.
  11. **Fecho espelhado (20–40 s)**: volte à cena da abertura com as mesmas palavras de lugar e data, feche com uma frase em três
      tempos ("o segredo durou dois meses, o garimpo doze anos, e no lugar do ouro ficou um lago") e repita a linha do arco.
  12. **Pedidos finais (20–35 s)**: like; comentário com pergunta ligada ao tema (de que cidade veio o seu parente? onde você
      estava?); qual história contar depois (pode sugerir uma e pedir uma palavra-chave); compartilhar; inscrever-se.
- **Plante e colha (2–3 por vídeo)**: apresente cedo uma pessoa, um lugar ou um material ("guarde esse nome", "esse metal ainda
  volta nesta história") e traga de volta nos capítulos finais.
- **Frases de fórmula** (livres para usar ou variar; lista completa em `estrutura-narrativa-medida.json` › `frases_de_formula`):
  promessa — "Até o fim deste vídeo, cada uma dessas perguntas vai ter resposta."; arco/fecho — "Essa foi a história de…, do… ao…";
  pedidos — "Se você chegou até aqui, deixe o seu like… comenta qual história você quer ver… manda para alguém que gosta de
  história… e se inscreve no canal." Toques do canal, se quiser: "Do… ao…: essa foi a curva desta história."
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

*Computador novo:* se não houver Voicebox, instale do site oficial e baixe Qwen3-TTS 1.7B, Kokoro 82M e Whisper (CUDA só se o Romeu
disser que sim). Depois **pergunte qual voz usar** (voz padrão do Voicebox · "vou criar ainda, não gere a voz" · digitar o nome de um
perfil) e guarde a resposta na memória (passo 1.4.d e seção 2 do `PROMPT-INICIAL.md`). Não importe arquivo de voz por conta própria.

*Gerar a narração:* `gerar-voz.bat` (duplo clique, Voicebox aberto) ou `powershell -ExecutionPolicy Bypass -File voz_voicebox.ps1
-Perfil "<voz escolhida>"` — lê `narracao.txt`, salva `narracao/b001.wav…`, pula os prontos e escreve o andamento em `voz-log.txt`.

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

## Entonação (voz "sem emoção")
A voz "Adam Narrador" é um clone no Qwen3-TTS. Nesse modo o modelo **copia o jeito de falar da amostra de referência**: amostra
lida de forma neutra = narração inteira neutra. Instrução de entrega ("fale com emoção") quase não funciona em voz clonada.
O que fazer, em ordem de efeito:
1. **Regravar a amostra** (20–30 s, sem música, microfone perto, sala sem eco) **contando uma história**, não lendo:
   variar o tom, segurar a pausa antes da revelação, enfatizar números e nomes, subir no fim da pergunta. Texto sugerido:
   > "Rio de Janeiro, novembro de 1904. A cidade amanhece em silêncio… e, ao meio-dia, já está em guerra. Bondes virados.
   > Lampiões quebrados. Barricadas no meio da rua. Mas por quê? O que levou milhares de pessoas a enfrentar o Exército…
   > por causa de uma vacina? Para entender, a gente precisa voltar alguns anos. E conhecer um homem que o Rio inteiro
   > aprendeu a odiar."
   No Voicebox: abra o perfil, adicione a amostra nova (com o texto exato que foi falado) e remova a antiga.
2. **Várias versões por bloco**: `python voz_voicebox.py --takes 3` gera 3 versões (sementes diferentes) e fica com a de maior
   variação de tom; as outras ficam em `narracao/takes/` para trocar de ouvido. Custa 3x o tempo do Voicebox.
3. **Escrever para ser falado** (roteiro): frases curtas; "?" de verdade nas perguntas; "…" antes de revelação; travessão para
   aposto ("Oswaldo Cruz — o homem mais odiado do Rio —"); número por extenso; um bloco = uma ideia.
4. `--instrucao "..."` existe no `voz_voicebox.py`, mas só vale se o motor aceitar; o Voicebox recusa com aviso se não aceitar.
A correção de velocidade e volume do `montar.py` não achata a entonação: medido, a variação de volume dentro do bloco fica igual
(8,8 dB antes, 9,1 dB depois) e o tom não é mexido (atempo mantém a altura).
