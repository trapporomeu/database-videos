# O que esta análise pede no nosso motor (lista de trabalho)
Comparação entre o que foi medido no Cartógrafo e o que o motor SVG (v9.1) faz hoje. Ordem = impacto esperado.

1. **Câmera com aceleração (sino) e em etapas** — hoje o motor move a câmera em velocidade constante (ou "suave" só como
   opção). Fazer o padrão: `ease` em sino na maioria dos planos de movimento, `etapas:[{c,z,dur},{pausa},…]` para planos
   longos (visita guiada com paradas onde entra o texto), e "recuo que freia" para ligar close → aberto.
2. **Multidões grandes e densas** (dezenas a centenas, cada pessoa diferente) e **ação coletiva** (fila andando, gente
   trabalhando em série). Nosso v2 tinha 1–5 pessoas por cena.
3. **Mãos em close** como peça pronta: assinar, carimbar (com carimbo que "bate"), entregar, apontar, virar página, riscar.
4. **Mesa vista de cima** (documentos, jornal, notebook, recortes com linha vermelha) e **corte/raio-X** como cenários prontos.
5. **Carimbos** MITO / FATO / EM DEBATE / NEGADO sobre o papel de citação (entram ~0,65 s depois, com "baque").
6. **Pergunta que se monta palavra por palavra** junto com a voz e atravessa cortes (precisa dos tempos de cada palavra:
   vêm da transcrição da narração).
7. **Fogo**: línguas independentes mudando de forma a cada quadro, com amplitude grande — o nosso oscila suave e igual.
8. **Fumaça de borda desfocada**, **fumaça de canhão** achatada rente à água, **chuva** de riscos finos por cima de tudo.
9. **Piscada** (~3 quadros) e balanço mínimo de cabeça nos closes; pernas girando no quadril a ~1,5 ciclo/s.
10. **Tempo passando dentro do plano** (luz da janela ciclando dia/noite; personagem que some e deixa o objeto).
11. **Rota que se desenha e se desfaz**, aviãozinho/navio seguindo a rota, alfinetes, círculo pulsando.
12. **Camada de primeiro plano** (folhagem/grama) com paralaxe nos travellings.
13. **Cortina de objeto** (folhagem passando) como transição rara; o resto corte seco + mergulho no preto nos capítulos
    (escurece ~0,45 s, clareia ~0,3 s).
14. Contorno dos textos: já trocado para cantos redondos (v9); conferir espessura com `micromovimentos.md` §1.

## Efeitos (de `efeitos-visuais.md`)
15. **Flash/clarão** como peça: retângulo branco 0,85 → 0 linear em 0,3 s (foto) ou 3 quadros parado + 0,43 s (clarão);
    foto P&B que entra junto com o flash.
16. **Hora mudando dentro do plano**: `ceu:{de:'dia',para:'noite',dur}` com passagem pelo laranja (entardecer 2,4 s com
    patamar laranja), ciclo dia/noite repetido (0,87 s por ciclo, seno), postes/janelas acendendo; luz do cômodo apagando
    em 1 s.
17. **Halo radial** padrão para todo ponto de luz (vela, poste, tocha, brilho azul, ouro), com pulso opcional (sirene: a
    cada 1,5 s, sobe 1 quadro, cai 6; vela: oscilação mínima).
18. **Fumaça em bolas**: emissor de círculos cinza semitransparentes subindo ~110 px/s, crescendo 3–4x e clareando, várias
    colunas defasadas, algumas bolas na frente; vapor branco = bolas maiores e lentas.
19. **Chuva piscada**: ~140 riscos finos (2×30 px, 10–15°, opacidade 0,6) sorteados de novo a cada quadro, por cima de
    tudo, + poças.
20. **Água**: afundar (inclina ~10° e desce 1 casco em 6 s), respingo (cone branco 0,5 s + 3 anéis elípticos 1 s), espuma
    redesenhada a cada quadro, objetos boiando, mergulho com raios de luz diagonais.
21. **Anéis concêntricos** (som, sinal, brilho): um novo a cada 0,3–0,4 s, crescendo e sumindo, ~3 visíveis.
22. **Escurecer com nuvens + relâmpago difuso** (o fundo da nuvem acende em 3 quadros, piscada dupla).
23. **Acumular** (pontos aparecendo aos poucos num objeto, marcas X uma a uma) e **inflar** (balão 3,5 s com freio).
24. **Relógio acelerando** como peça de "tempo passou".

## Do 5º vídeo (Lampião, `lampiao-o-que-muda.md`)
25. **Carimbos de certeza** como rotina: EM DEBATE / FATO / MITO sobre o papel de citação (15 no vídeo); o papel cita a
    fonte ("segundo um historiador", "pelo boletim oficial") e, em frase de época, avisa "na grafia original".
26. **Repetir a pergunta-gancho na tela** (mesmas palavras, montando) logo antes de responder; ponte com pergunta nova no
    fim de um capítulo.
27. **Caixa de comentário** (pílula escura + ícone de balão amarelo) no pedido de comentário, e cena que corta para sépia.
28. **Infográfico que se monta num plano longo** (30–40 s): ícone → fios → pessoas → halos uma a uma → traço que ganha cor.
29. **Peças novas**: balança (comparar pesos/valores), calendário voando (4,5 anos/s) e dias riscados, rolo de filme,
    fotograma P&B com perfurações, cinema, visão pela lente, retratos-silhueta com "?", balões de fala com "?".
30. **Fusão longa só no fecho** (1,0 s linear) ligando o primeiro e o último lugar da história.
31. **Câmera mais calma** e corte mais rápido (11,4 planos/min, mediana 4,2 s): menos mergulho, mais plano parado com o
    movimento vindo de dentro da cena.
32. **Mãos em close** em quase todo capítulo e **objetos no lugar dos mortos** (chapéus, canecas).
