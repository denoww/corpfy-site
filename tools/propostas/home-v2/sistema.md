# Sistema visual comum · home v2 (26/12/2026)

Base das 5 propostas (A–E). Tirado do PDF de portfólio aprovado (22/12). Cada proposta decide a
composição; tokens e peças vêm de `sistema.css` (variáveis `--cf-*`, classes `.cf-*`).
Conferido renderizando a 1366 e 390 no Chrome headless.

**O que o PDF tem e o site não:** foto grande que escorre para o fundo, ícone do produto "pisando"
na borda da foto, só duas superfícies (#121212 e #1C1C1C), poucos tamanhos de letra com muito
contraste entre eles, o verde usado com parcimônia e a cor de cada produto só como acento.

## Grade
- Mobile-first: **390** = 4 colunas · **720** = 8 · **1024+** = 12 (desenho alvo **1366**).
- Conteúdo com no máximo **1200 px**, texto corrido com no máximo **40rem** (~65 caracteres), mídia sangrada com no máximo **1440 px**.
- Margem lateral 20 → 40 px, vão da grade 12 → 24 px, espaço entre seções 64 → 128 px (tudo fluido com `clamp`).
- `.cf-grade` com `--s / --s-md / --s-lg` em cada filho; `.cf-auto` para grade de cartões; `.cf-sangra` para foto de borda a borda.

## Tipografia: só fonte do sistema (`ui-sans-serif`, Inter se já estiver instalada, SF, Segoe, Roboto). Nada é baixado.
| Peça | 390 → 1366 | Peso | Entrelinha |
|---|---|---|---|
| `.cf-display` (H1) | 40 → 76 | 800, −0,035em | 1,02 |
| `.cf-t1` (nome do produto, seção) | 32 → 52 | 700, −0,025em | 1,08 |
| `.cf-t2` (manchete do produto) | 24 → 36 | 700 | 1,15 |
| `.cf-manchete` ("quem somos") | 20 → 26 | 500 | 1,3 |
| `.cf-t3` (cartão, preço) | 18 → 21 | 700 | 1,3 |
| `.cf-lede` / corpo / `.cf-peq` | 17→20 / 16→17 / 14→15 | 400 | 1,5–1,55 |
| `.cf-meta` / `.cf-olho` | 13 / 12 em caixa alta, +0,14em | 400 / 700 | — |
Piso: **nada abaixo de 12 px**. Proporções medidas no PDF (corpo = 1: capa 3,7, produto 2,5, título 1,9).

## Espaçamento: base 4 → `--cf-e-1..10` = 4, 8, 12, 16, 24, 32, 48, 64, 96, 128.

## Paleta e contraste (AA conferido)
- Fundo `#121212`, superfície `#1C1C1C` (hover `#242424`), fio `#2C2C2C`.
- Texto `#F2F2F0` (16,7:1), secundário `#B5B5B0` (9,1:1), meta `#96968F` (≥ 5,2:1 nas 3 superfícies).
- Verde `#1DB954` **só** destaque, ponto, fio, foco, ou fundo com texto `#121212` (7,24:1). Branco sobre ele reprova (2,59:1).
- Botão de ação `#117A37` com branco (5,44:1). WhatsApp `#075E54` com branco (7,67:1), **sempre ícone + rótulo**, com contorno `#0B7A6D` porque o preenchimento some no escuro (2,44:1).
- Produto: `.cf-p--<slug>` define `--cf-p` (preenchimento: ícone, selo de categoria, tinta da foto; branco ≥ 4,5:1) e `--cf-p-claro` (texto e fio no escuro, ≥ 5,6:1). O marinho do Sistema da Escola ganha contorno claro no selo.
- Pontinho de estado: no ar `#1DB954`, piloto `#E3B341`, novo `#F472B6`. Sistema da Escola não leva selo de estado.

## Mídia (`.cf-midia`)
Foto ou poster em `object-fit: cover`. Duas camadas por cima: tinta radial da cor do produto na
base e degradê para o fundo (topo levemente escurecido para o selo ler; base = cor da página,
ou `#1C1C1C` dentro do cartão). Proporção 4:5 em 390, 16:10 em 720, 21:9 em 1024+.
Miniatura sobreposta com fio de 2 px na cor clara e `--cf-sombra-2`. **Play** = círculo branco
94% com triângulo `#121212` desenhado em CSS sobre o poster (o vídeo só carrega no clique; é
`<button>` com `aria-label`), mais o rótulo "Assistir ao vídeo | 0:35". Cantos: botão 12, cartão 16,
mídia recortada 24, ícone 24% (squircle). Sombras só de profundidade, nunca de contorno.

## Componentes
`.cf-bt--primario` (verde de ação), `.cf-bt--marca` (verde com texto escuro), `.cf-bt--wa`,
`.cf-bt--fantasma` (Site/Entrar, com host em 2ª linha); `.cf-acoes` = linha WhatsApp | Site | Entrar
do PDF. Alvos de toque ≥ 44 px. `.cf-chip` (público, com contagem; selecionado inverte o
preenchimento, então não depende só de cor; rola de lado em 390). `.cf-cartao` (mídia 16:10,
ícone pisando na borda, categoria na cor clara, cartão inteiro clicável, botões por cima).
`.cf-selo-cat`, `.cf-selo` (estado e "ilustração"), `.cf-item` (01, 02…), `.cf-preco` (fio verde),
`.cf-indice` (lista da página 2), `.cf-demo` (página 13), `.cf-orbita` (capa e fecho),
`.cf-marcador`, `.cf-contador`, `.cf-topo`, `.cf-rodape`.

## Movimento
Anima: hover (cartão sobe 3 px, play e poster crescem 4–6%), revelar ao rolar (sobe 16 px e
acende, 700 ms, irmãos escalonados por `--atraso`), foto do produto aproxima de 1,06 para 1 ao
entrar, órbita gira a 120 s por volta (ícones contra-giram, pausa no hover) e o núcleo respira em 4 s.
Sem JS nada fica escondido (o revelar só age com `html.js`). **`prefers-reduced-motion`:** quadro
final parado, sem rotação, sem revelar, sem zoom, transições a 0,01 ms; vídeo não toca sozinho.
`forced-colors` devolve contorno a botões, chips, cartões e selos.
