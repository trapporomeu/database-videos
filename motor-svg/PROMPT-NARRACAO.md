# Prompt: do tema ao vídeo (estilo documentário ilustrado — Curva de Nível)

Use em duas etapas. Em cada uma, cole o texto abaixo no Claude junto com o tema.

## Etapa 1 — pesquisa e narração
Escreva a narração de um documentário ilustrado sobre **<TEMA>**, em português do Brasil, para o canal Curva de Nível.
- Pesquise antes (fontes confiáveis: Fiocruz, Arquivo Nacional, artigos acadêmicos, grandes jornais). Use só datas, nomes e números confirmados; quando a fonte disser "cerca de", diga "cerca de".
- Estrutura: **abertura** (cena forte no meio da ação, 45–60 s) → capítulos numerados com título curto (I, II, III…) → **epílogo** que fecha a ideia.
- Tom: explicativo, calmo, frases curtas, um fato por frase, verbos concretos. Fale com o espectador ("a gente precisa voltar alguns anos").
- Escreva números e datas por extenso (a voz sintética lê melhor).
- Tamanho: ~1.000 palavras = ~10 min; ~3.000 palavras = ~30 min.
- Entregue em blocos de 1 a 3 frases. Para cada bloco diga o que deve aparecer na tela (lugar, pessoas, ação, plano aberto/médio/próximo, se é mapa, cartão com número ou retrato com placa de nome).

## Etapa 2 — blocos → arquivo de blocos
Transforme a narração em `blocos-<tema>.json` no formato de `gerar_revolta.py` (leia esse arquivo e `PROMPT-ROTEIRO.md` antes):
- Cada bloco: `texto` (a fala) + `planos` (1 a 4 planos com peso `p`; o tempo do áudio é dividido pelos pesos).
- Opcional no bloco: `cartao:{num,titulo}` (abre capítulo), `local:{titulo,sub}` (lugar e data).
- Opcional no plano: `placa:{nome,funcao,lado}`, `papel:{sup,titulo}`, `local`, `transicao:"mergulho"`, `cam`.
- Ritmo: um plano a cada ~5–7 s; maioria aberto com pessoas pequenas; varie aberto/médio/próximo/detalhe.

## Etapa 3 — montar e gravar
```bash
python montar.py blocos-<tema>.json          # voz provisória, tempos, roteiro.json, narracao.wav, legendas.srt
python analise/verifica_direcao.py roteiro   # ninguém anda de costas
python render.py --workers 4 --jpg --audio narracao.wav --saida video.mp4
```
**Voz definitiva:** gere cada linha de `narracao.txt` no ElevenLabs (mesma voz e configurações para todas) e salve como
`narracao/b001.mp3`, `b002.mp3`… Rode `montar.py` de novo: os tempos dos planos se ajustam ao novo áudio. Depois grave.
