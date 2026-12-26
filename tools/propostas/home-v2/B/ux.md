# Proposta B · Órbita (UX, 1 página)

**Rumo.** A primeira dobra é a capa do PDF virando a navegação: o núcleo verde (o motor) com os 10 ícones girando devagar (120 s por volta) e a manchete "Dez produtos de software sobre um motor". Passar o mouse num ícone (desktop) ou tocar nele (celular) abre a "página" daquele produto, igual à do PDF: foto, selo de categoria e de estado, ícone pisando na foto, nome, para quem, título, descrição, preço, WhatsApp | Site | Entrar e os itens numerados. Abaixo vêm "Quem somos", a lista dos 10, as demonstrações do Seu Condomínio e o fecho "Não sabe qual produto serve para você?".

**Para quem fica melhor.** O lead que ainda não sabe o nome do produto e precisa explorar: a órbita mostra os 10 de uma vez, com nome embaixo no desktop, e cada passada de mouse já responde "o que é, para quem, quanto custa". Também é a que mais parece o PDF que o Rodrigo aprovou.

**Tarefa principal.**
- Lead: olha a órbita, passa o mouse ou toca, o painel abre ao lado (desktop) ou logo abaixo (celular, a página rola até ele), e o **WhatsApp ocupa a linha inteira**, acima dos itens, para caber na dobra. Setas no painel andam entre os 10 sem voltar à órbita.
- Cliente: **Entrar** fica fixo no topo, com a lista das 10 entradas (Seu Condomínio primeiro), e o atalho "Já sou cliente · Entrar no meu produto" na capa abre esse menu.

**O que aparece primeiro.** Desktop 1366: manchete, frase do motor, "Nós não investimos. Nós construímos." e os dois caminhos à esquerda; a órbita de 600 px à direita. Com um produto aberto, o painel ocupa a coluna da manchete, a órbita fica presa ao rolar, para e destaca o escolhido (os outros apagam). Celular 390: manchete, órbita (alvos de 44 px, para no primeiro toque para o ícone não andar debaixo do dedo), dica "Toque num produto para abrir" e o restante da capa.

**Sem JS e com movimento reduzido.** A lista dos 10 está sempre na página, e sem JS as 10 páginas de produto aparecem completas embaixo dela (cada ícone da órbita é âncora para a sua). Com movimento reduzido nada gira nem desliza. Link `#p-<slug>` abre o produto direto.

**O que se ganha em relação ao site atual.**
- A capa vira o portfólio: os 10 produtos na primeira dobra, num gesto, sem filtro nem rolagem.
- O conteúdo do produto é o do PDF aprovado (título, bullets, preço, host de Site e Entrar), não só uma frase.
- Fotos reais e vídeos (Fada, Escola, Portaria do Futuro) no lugar das mini-telas ilustradas.
- Demonstrações por papel do Seu Condomínio entram na home.

**O que se perde.**
- O filtro "Para quem é" com contagem: aqui o público aparece no painel e na lista, mas não filtra.
- As mini-telas animadas, a sala de controle, as trilhas Piloto/Novo/No ar (o estado vira só o selo), "Como nasce", a "décima janela" e o FAQ visível (no protótipo não entraram; o FAQ e o JSON-LD voltariam no `build.py`).
- No desktop, abrir um produto esconde a manchete (o X volta); a órbita gira, o que exige mira de quem tem pouca precisão no mouse (ela para no hover e no foco).
- Ponto de atenção: a foto do Sistema da Escola tem texto gravado que encosta no nome no painel; na versão final, usar um recorte sem texto.
