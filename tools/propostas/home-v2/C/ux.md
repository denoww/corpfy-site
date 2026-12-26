# Proposta C · Streaming

**A ideia:** a home vira uma tela de serviço de streaming escuro. Primeiro vem um destaque de
cinema, depois fileiras de pôsteres por público, e quem quer ver o produto funcionando tem uma
fileira só de vídeos. A foto e a cor de cada produto aparecem antes do texto, como no PDF.

## Para quem funciona melhor
- **O lead que chega sem saber o nome do produto.** Ele se acha pelo público ("Escolas",
  "Condomínio"...), com a mesma lista `FILTROS` do `build.py`, e reconhece o negócio dele na foto.
- **O celular.** Fileiras que rolam de lado com o dedo são um gesto que todo mundo já conhece; a
  página fica curta mesmo com 10 produtos repetidos em 6 fileiras.
- **Quem quer ver antes de ler.** O destaque toca o vídeo ali mesmo (Fada 0:35, Escola 0:54), e
  a fileira "Assista funcionando" junta os 9 vídeos, incluindo as 6 demonstrações por papel.

## Tarefa principal, em toques
- **Lead → WhatsApp:** fileira do público → toque no pôster → o detalhe abre ali mesmo (foto ou
  vídeo, manchete, bullets, preço) → **WhatsApp** com a mensagem do produto. São 2 toques. Os
  slides do destaque já trazem WhatsApp, e o topo tem o WhatsApp geral.
- **Cliente → Entrar:** **Entrar** fica sempre no topo (menu com os 10 endereços e o ícone de
  cada um), em todo detalhe aberto e no rodapé.

## O que aparece primeiro (1366 e 390)
1. O destaque ocupa a tela: a foto do produto, o selo da categoria, o nome grande, "Para quem", a
   manchete do PDF e os botões Assistir / WhatsApp / Mais informações.
2. As abas dos 5 destaques (Fada, Sistema da Escola, Seu Condomínio, Corpflix, baterponto),
   com uma barra de tempo. A troca acontece a cada 7 s e para no hover, no foco, no vídeo, em aba
   escondida e no botão de pausa (WCAG 2.2.2). Com movimento reduzido, nada troca sozinho.
3. Logo abaixo vêm o H1 do PDF ("Dez produtos de software sobre um motor") e os atalhos "Para
   quem é", que levam a cada fileira.

## Acessibilidade e teclado
Cada pôster é um `<button aria-expanded>`. O detalhe recebe o foco no nome do produto, e **Esc**
fecha e devolve o foco ao pôster. No desktop há setas para rolar as fileiras; com Tab, o
navegador rola a fileira sozinho. O link `#p-<slug>` abre o produto na fileira "Todos os
produtos". Todo vídeo do YouTube é um link para fora, sem embed nem script de terceiro.

## O que se ganha em relação ao site atual
- **Fotos de verdade** no lugar das mini-telas ilustradas. É o que o Rodrigo achou bonito no PDF.
- **Vídeo na primeira dobra** e uma fileira de demonstrações que hoje não existe.
- **O público vira navegação visível** (6 fileiras) em vez de um filtro que esconde produtos.
- **O detalhe abre no lugar**, sem gaveta por cima: o lead não perde a fileira que estava vendo.

## O que se perde
- **A visão dos 10 de uma vez.** Fora da fileira "Todos os produtos", só cabem uns 5 pôsteres por
  tela, e no celular só 2. Quem gosta de comparar precisa rolar de lado.
- **Repetição:** baterponto aparece em 5 fileiras e atendeaqui em 4, o que é natural num catálogo
  de streaming mas parece estoque pequeno para quem lê com atenção.
- **Saem da home** a sala de controle, as trilhas (piloto / novo / no ar, que viram só o selo do
  pôster), o "Como nasce", o FAQ e o motor animado do fecho. Se ficarem, entram depois das fileiras.
- **SEO:** os textos de cada produto ficam em `<template>` até o clique. Na versão final, eles
  precisam ir para o HTML visível, por exemplo com `<details>` ou um bloco sem JS.
- **Peso:** cerca de 25 fotos em JPG, carregadas com `loading="lazy"`. Na versão final, elas
  precisam ir para WebP/AVIF com `srcset`.
