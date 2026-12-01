import json, sys
E = json.load(open(sys.argv[1])); nomes = {'SP': 'Serra Pelada', 'FO': 'Fordlândia', 'CE': 'Césio-137', 'GP': 'Guerra do Paraguai', 'LA': 'Lampião'}
f = lambda x, n=1: ('—' if x is None or x != x else f'{x:.{n}f}'.replace('.', ','))
L = ['# Medições automáticas — todos os quadros', '',
     'Cada quadro dos vídeos (30 fps) analisado em 480x270: corte, transformação da câmera entre quadros (zoom, deslocamento do centro',
     'em px de 1080p, rotação), área que muda depois de compensar a câmera (o que se mexe dentro da cena), fluxo óptico por faixa da',
     'tela e cor. Planos ≥ 2 s para as estatísticas de câmera e movimento. Scripts: `ferramentas/quadros.py`, `planos.py`, `estat.py`.', '']
cab = '| | ' + ' | '.join(nomes[e['video']] for e in E) + ' |'; sep = '|---|' + '---|' * len(E)
def linha(rot, fn): return '| ' + rot + ' | ' + ' | '.join(fn(e) for e in E) + ' |'
L += ['## Cortes e ritmo', cab, sep,
      linha('duração (min)', lambda e: f(e['minutos'])), linha('planos', lambda e: str(e['planos'])), linha('planos por minuto', lambda e: f(e['planos_por_min'])),
      linha('duração do plano: p10 / p25 / mediana / p75 / p90 (s)', lambda e: ' / '.join(f(e['dur_planos_s'][k]) for k in ('p10', 'p25', 'mediana', 'p75', 'p90'))),
      linha('cortes secos de 1 quadro', lambda e: str(e['cortes_secos'])), linha('mergulhos no preto (cartões/vinheta)', lambda e: str(e['mergulhos_no_preto'])),
      linha('outras trocas graduais', lambda e: str(e['fusoes'])), '',
      '## Câmera', cab, sep,
      linha('parada (< 0,25 %/s de zoom e < 3 px/s)', lambda e: f(e['cam_parada_pct']) + ' %'),
      linha('aproxima / afasta', lambda e: f(e['aproxima_pct']) + ' % / ' + f(e['afasta_pct']) + ' %'),
      linha('velocidade do zoom %/s: p25 / mediana / p75 / p90', lambda e: ' / '.join(f(e['zoom_pct_s'][k], 2) for k in ('p25', 'mediana', 'p75', 'p90'))),
      linha('zoom total ao aproximar: mediana / p90 / máx', lambda e: ' / '.join(f(e['zoom_total_aprox'][k], 2) for k in ('mediana', 'p90', 'max'))),
      linha('mergulhos (zoom > 30 % no plano)', lambda e: f(e['mergulho_mais30_pct']) + ' %'),
      linha('pan px/s: p25 / mediana / p75 / p90', lambda e: ' / '.join(f(e['pan_px_s'][k]) for k in ('p25', 'mediana', 'p75', 'p90'))),
      linha('travellings > 500 px', lambda e: f(e['travelling_mais500px_pct']) + ' %'),
      linha('maior pan num plano (px)', lambda e: f(e['pan_total_max'], 0)),
      linha('perfil do zoom (início/meio, fim/meio)', lambda e: ' / '.join(f(x, 2) for x in e['perfil_zoom_ini_fim_sobre_meio'])),
      linha('perfil do pan (início/meio, fim/meio)', lambda e: ' / '.join(f(x, 2) for x in e['perfil_pan_ini_fim_sobre_meio'])),
      linha('rotação máx p95 (graus)', lambda e: f(e['rot_max_graus_p95'], 2)), '',
      '**Tipo de movimento da câmera** (velocidade em 10 partes do plano): sino = começa parada, acelera, freia até parar;',
      'freia = rápida no começo e para; acelera = o contrário; várias etapas = anda, para, anda (≥ 2 picos); constante = velocidade',
      'parecida do começo ao fim; parada; irregular = o resto.', '', cab, sep]
tipos = ['sino', 'varias_etapas', 'constante', 'freia', 'acelera', 'parada', 'irregular']
for t in tipos: L.append(linha(t.replace('_', ' '), lambda e, t=t: f(e['tipo_movimento_camera_pct'].get(t, 0)) + ' %'))
L += ['', '## Movimento dentro da cena (câmera compensada)', cab, sep,
      linha('área que muda de um quadro para o seguinte, por plano: p25 / mediana / p75 / p90 (% da tela)', lambda e: ' / '.join(f(e['area_mexe_por_quadro'][k], 2) for k in ('p25', 'mediana', 'p75', 'p90'))),
      linha('frequência dominante do movimento (Hz): p25 / mediana / p75', lambda e: ' / '.join(f(e['freq_mov_hz'][k], 2) for k in ('p25', 'mediana', 'p75'))),
      linha('paralaxe (diferença topo × base nos pans): mediana / p90 |x|', lambda e: f(e['paralaxe']['mediana'], 3) + ' / ' + f(e['paralaxe']['p90_abs'], 2)),
      linha('luz (0–255): p10 / mediana; planos escuros (< 60)', lambda e: f(e['luz']['p10'], 0) + ' / ' + f(e['luz']['mediana'], 0) + '; ' + f(e['luz']['escuros_pct']) + ' %'), '',
      '**Onde a cena se mexe** (média da área que muda por quadro, grade 4×4 da tela, em % — linha de cima = topo da tela):', '']
for e in E:
    L.append(f"- {nomes[e['video']]}: " + ' · '.join('[' + ' '.join(f(x, 2) for x in r) + ']' for r in e['onde_mexe_grade_4x4']))
open(sys.argv[2], 'w').write('\n'.join(L) + '\n'); print('ok')
