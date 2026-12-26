# Proposta E, "Guiado": nota de UX

**Para quem fica melhor:** o lead que chega sem saber o nome de nenhum produto (veio do Google, de um
assistente de IA ou de uma indicação) e só sabe dizer o que faz da vida: "tenho uma escola", "sou
síndico". É o lead que o site atual obriga a ler 10 janelas para achar a dele.

**Tarefa principal**
- Lead: responde a uma pergunta (um toque no cartão do negócio), vê só os produtos que servem e
  chama no WhatsApp daquele produto. São 2 toques: cartão e WhatsApp.
- Cliente: "Entrar" no topo (visível também em 390) ou o cartão "Já sou cliente", que abre os 10
  Entrar ali mesmo, com o host embaixo de cada um. É 1 toque até a lista.

**O que aparece primeiro:** só a pergunta "Qual é o seu negócio?", com 9 cartões grandes com foto:
Escola, Condomínio, Salão e consultório, Empresa, Obra, Hospedagem, Casa e vizinhança, Já sou
cliente e Ver todos. Cada cartão mostra os ícones e os nomes dos produtos que vai abrir.
Depois da escolha (`?para=escolas`) aparece a seção do público: o produto principal na página do
PDF (foto grande sangrada, vídeo com play, ícone pisando na foto, manchete, os itens numerados,
preço e a linha WhatsApp | Site | Entrar). Os outros 2 entram em "Também para escola", no mesmo
formato, só que compacto. Quando o público tem 5 produtos (Condomínio, Empresa), os 2 que sobram
viram links "Também:". Chips trocam de negócio sem voltar ao topo.
O WhatsApp ganha destaque máximo: é o primeiro botão de cada produto, o do topo passa a dizer
"WhatsApp · Sistema da Escola" e, no celular, uma barra fixa embaixo leva o mesmo número.

**URL e sem JS:** `?para=<público>` (as chaves do `FILTROS` atual, mais `obra` e `casa`), `?p=<slug>`
e `#p-<slug>` abrem direto. Sem JS a página vem em ordem: pergunta, lista Entrar, índice "Por
negócio" e as 10 páginas de produto, catálogo e fecho. Nada fica escondido.

**O que se ganha em relação ao site atual**
- Uma decisão por tela: o lead não compara 10 mini-telas; o que não serve para ele nem aparece.
- O formato do PDF que o Rodrigo aprovou (foto, itens numerados, preço) substitui as mini-telas
  ilustrativas, e o preço fica à vista sem abrir gaveta.
- O WhatsApp chega com a mensagem do produto certo, então a conversa começa qualificada.
- O cliente acha o Entrar dele sem rolar.

**O que se perde**
- A vitrine "dez janelas" deixa de ser a 1ª dobra: quem quer só passear vê o catálogo em "Ver todos".
- Trilhas (piloto, novo, no ar), "Como nasce", "A décima janela", dúvidas e o fecho animado do motor
  saem da home. O estado de cada produto sobrevive só como selo.
- Um clique a mais antes de ver qualquer produto. Quem não se reconhece em nenhum cartão depende do
  "Ver todos" ou do WhatsApp geral do fecho.
- "Obra" e "Casa e vizinhança" são públicos novos no filtro (vêm do "Para quem" do PDF); o
  `build.py` precisaria ganhá-los.
