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
