# Proposta D · "Revista" (UX)

**Para quem fica melhor:** o lead que chega sem saber o nome do produto e precisa *reconhecer* o seu caso
pela foto: o salão, a escola, o condomínio, a obra. A home funciona como uma capa: ninguém lê nada antes
de ver o produto. O cliente que já sabe o que usa fica bem servido também, porque o Entrar está sempre no topo.

**Tarefa principal**
- *Lead → produto → WhatsApp:* manchete, mosaico, toque no bloco, página do produto aberta por cima
  (`#p-<slug>`), botão WhatsApp com o número do produto. São 2 toques do início até o WhatsApp. Também dá
  para falar no WhatsApp geral direto da capa, do topo e do fecho, sem escolher produto.
- *Cliente → Entrar:* o botão "Entrar" do topo abre a lista dos 10 com o endereço de cada um (funciona
  sem JS, com `<details>`). A mesma lista está no rodapé. São 2 toques.

**O que aparece primeiro (1366):** a manchete do PDF em ~100 px, a frase de apoio, o marcador e o
WhatsApp. Logo depois vem o topo do mosaico, com Seu Condomínio e Sistema da Escola grandes e o play já
visível. **(390):** a manchete, o WhatsApp e o bloco do Seu Condomínio.

**Ritmo da página:** capa e mosaico (10 blocos: 3 grandes com vídeo ou foto forte, 3 médios e 4 pequenos,
cada um com a tinta da cor do produto, o número da página no PDF, o logo, o nome e o título de benefício),
depois a faixa clara do manifesto "Nós não investimos. Nós construímos." com o "quem somos", o índice do PDF
(produto, categoria, para quem), as demonstrações por papel em grade, o fecho com a órbita e o rodapé com o
Entrar. A página do produto reproduz a página do PDF: barra "02/10 · categoria", foto com tinta e play, ícone
pisando na foto, para quem, manchete, itens 01–04, miniaturas, preço, WhatsApp | Site | Entrar e
anterior/próximo. Esc ou o X voltam para o bloco de onde o visitante saiu.

**Ganha em relação ao site atual**
- Foto de verdade no lugar das mini-telas ilustrativas: sai o selo "ilustração" e a dúvida "isso é real?".
- A hierarquia fica clara: o tamanho do bloco diz o que pesa mais, em vez de 10 janelas quase iguais.
- A página do produto é a página do PDF que o Rodrigo aprovou, com preço e os 3 botões juntos.
- A página fica menor: as seções de estágio, "como nasce" e "a décima janela" saem; a FAQ pode voltar como `<details>` no fim.
- Os vídeos (Fada, Escola) só carregam no clique. O YouTube abre fora do site, sem script de terceiro.

**Perde em relação ao site atual**
- O filtro "Para quem é": o índice com a coluna "para quem" faz esse papel, mas não filtra.
- As trilhas Piloto/Novo/No ar como seção: o estado vira só selo (Novo e Em piloto no bloco, todos na página do produto).
- A FAQ e o "décima janela" (o problema que nenhum produto resolve) saem da página. O fecho cobre uma parte com a frase do PDF.
- Há mais peso de imagem: são 10 fotos logo na dobra (as 3 grandes com eager e o resto com lazy).
- A ordem do mosaico é editorial (grandes primeiro), e não a cronológica do PDF. O número do PDF fica no canto de cada bloco.
