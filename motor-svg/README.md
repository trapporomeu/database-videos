# Motor SVG v3 — documentário ilustrado 2D (1920×1080)

Exemplo incluído: *A Revolta da Vacina* — 30 planos, 3 min 33 s.

## O que mudou na v2 (medido de novo nos quadros de referência)
- **Personagens**: cabeça ovalada com nariz-bola saindo do perfil, orelha escura dentro da cabeça, olho-ponto, sobrancelha
  grossa, bochecha rosada; pescoço longo; tronco retangular com faixa de sombra atrás; braços como cápsulas com traço fino
  um tom mais escuro (dobram no cotovelo); cinto com fivela; sapatos arredondados; vestidos longos; chapéus de época.
- **Espaço**: planos majoritariamente abertos, pessoas pequenas, muito céu com sol de halo grande, nuvens de base reta,
  morros com mata de copas redondas, casario colonial (janelas em arco, sacadas, platibanda com pináculos), chão liso com luz suave.
- **Textos**: sem palavras-chave. Só cartão de capítulo (numeral dourado + título em caixa alta), legenda de lugar/nome com
  barra dourada e cartão de papel com data.
- Fontes (Fraunces e Barlow Condensed, licença OFL) vêm junto na pasta `fontes/` — funciona offline e grava igual.

## Arquivos
| arquivo | o que é |
|---|---|
| `index.html` | player; com `?render` vira a tela de gravação |
| `biblioteca.js` | peças (pessoa, multidão, cidade, porto, interior, fachada, bonde, carroça, navio, fogo, fumaça…) |
| `motor.js` | desenha qualquer instante `t`: câmera, transições, cartão, legendas |
| `roteiro.json` / `roteiro.js` | o vídeo (rode `python json_para_js.py` depois de editar o JSON) |
| `render.py` | grava o MP4 (Playwright + ffmpeg) |
| `PROMPT-ROTEIRO.md` | prompt para transformar a narração em planos |
| `gerar_exemplo.py` | gera o roteiro de exemplo |

## Assistir e gravar
Abrir `index.html` direto funciona. Para gravar:
```bash
pip install playwright && python -m playwright install chromium     # ffmpeg no PATH
python render.py --de 0 --ate 20 --jpg                               # teste
python render.py --workers 4 --jpg --audio narracao.mp3              # vídeo completo
```

## v3
Calibrado por medição contra os quadros de referência. Ver `analise/RELATORIO.md`.
