# Parecer técnico: home v2 de www.corpfy.com (propostas A a E)

Autores: dev sênior + engenheiro, 26/12/2026. O documento só lê as propostas; não altera nada.

## Como foi medido

- Leitura de cada `mockup.html` e `ux.md` e dos `hero-*.png`.
- Os 5 mockups abertos em Chrome headless (Playwright), com e sem JS, em 1366×768 e 390×844.
  "Fotos no load" são as fotos que o navegador baixou até o `load` mais 1,5 s, que é o que a
  primeira visita paga. O LCP veio do `PerformanceObserver` em `file://`, sem rede; serve só para
  comparar as propostas entre si.
- `seo.py`: `texto_visivel()` e `confere_copy()` rodados contra cada mockup. **As 5 passam na regra
  de copy.**
- Grep de padrões: `loading`, `width`, `srcset`, `<template>`, `<dialog>`, `aria-*`,
  `prefers-reduced-motion`, `wa.me`, `/logar`, `?para`.
- Teste de WebP com Pillow sobre as 25 fotos de `midia/`.

Referência: a home atual tem `index.html` de 220 KB, **zero foto** (as mini-telas são HTML/CSS) e 2 `<img>` (logos).
Qualquer proposta acrescenta ~1,9 MB de JPG bruto. Esse é o ponto técnico que mais pesa.

## Tabela comparativa

| | A Catálogo | B Órbita | C Streaming | D Revista | E Guiado |
|---|---|---|---|---|---|
| Esforço específico (além do comum, ~10–14 h) | **M**, 8–12 h | **G**, 16–22 h | **G**, 22–30 h | **M**, 12–16 h | **M**, 12–16 h |
| Risco | baixo-médio | médio-alto | alto | médio | médio |
| Texto dos 10 no HTML (sem JS) | sim, 9,3 mil caracteres | sim, mas `display:none` com JS | **não**: `<template>`, 3,9 mil caracteres | sim, 10,6 mil caracteres | sim, mas `.js .pool{display:none}` |
| h1 único | sim ("Dez produtos…") | sim | sim | sim | sim, mas "Qual é o seu negócio?" (sem palavra-chave) |
| FAQ visível | não | não | não | não | não |
| Fotos no load, 1366 com JS | 1 · 95 KB | 6 · 205 KB | 12 · 1,21 MB | 16 · 1,32 MB | **25 · 1,86 MB** |
| Fotos no load, 390 com JS | 1 · 95 KB | 6 · 205 KB | 10 · 0,99 MB | 16 · 1,32 MB | 24 · 1,74 MB |
| Total de mídia referenciada | 1,94 MB | 1,82 MB | 1,82 MB | 1,94 MB | 1,94 MB |
| LCP provável | h1 (texto) | h1 (texto) | foto do destaque (98–127 KB) | foto grande do mosaico (~118 KB, sem `fetchpriority`) | h1 + 6 fotos dos cartões |
| `loading="lazy"` | 24 de 98 | 17 de 76 | 54 de 130 | 26 de 98, 3 eager | **0 de 120** |
| `width`/`height` (CLS) | 73 | 59 | 2 | **0** | 69 |
| Altura da página (1366 / 390) | 15,7k / 18,5k px | 4,2k / 4,6k | 5,2k / 5,1k | 5,5k / 6,8k | 4,4k / 7,1k (sem JS: 17,8k / 23,4k) |
| Movimento reduzido | sim | sim (órbita para) | sim (carrossel para) | parcial (só hover) | sim |
| Teclado/foco | bom | médio: alvo que gira | bom: Esc devolve o foco | **fraco**: sobreposição `aria-modal` sem trap de foco | médio: sem estilo de foco próprio |
| Sem JS | tudo aparece | tudo aparece embaixo | produtos ficam sem texto | tudo aparece | tudo aparece (catálogo longo) |
| Guardas do CI (wa.me, 8 `/logar`, copy) | passa | passa | passa | passa | passa |
| `?para=` | filtro sem URL | perde | vira fileiras (âncora) | perde | **mantém e amplia** |
| Entrar no topo | sim | sim | sim | sim (`<details>`) | sim + cartão "Já sou cliente" |
| WhatsApp | topo + por produto | topo + por produto | topo + slide + produto | topo + produto | topo com nome do produto + barra fixa no celular |
| Mini-telas | trocadas por foto | trocadas por foto | trocadas por foto | trocadas por foto | trocadas por foto |

## O que é comum às 5 (qualquer escolha paga isto)

1. **Imagens otimizadas.** As 25 fotos de `midia/` somam 1,91 MB em JPG.
   - Medido com Pillow: em **WebP q75** na mesma largura ficam 0,87 MB (−54%), e com no máximo 800 px de largura ficam 0,54 MB (−71%).
   - Fazer `<picture>` com WebP + JPG de reserva e `srcset` 480/800/1200/1600, com `sizes` certo, `width`/`height` sempre (CLS), `loading="lazy"` em tudo fora da dobra, `decoding="async"` e `fetchpriority="high"` só na foto do LCP.
   - AVIF é opcional: a máquina não tem `avifenc` e o Pillow daqui não tem AVIF. O WebP já cobre ~97% dos navegadores.
   - O gerador fica em `tools/home/imagens.py`, que não é publicado, e roda no `build.py`.
2. **Onde publicar a mídia.** Em `s/img/home/<slug>-<largura>.{webp,jpg}`, com caminho RELATIVO como o resto da home (funciona no github.io e no domínio).
   - `midia/` e `tools/` seguem fora do Pages (`_config.yml`).
   - Não versionar o original de 1600 px se ele não for servido.
3. **Sem JS, o lazy-loading some.** Pela especificação, `loading="lazy"` só adia com script ligado: medido, as 5 baixam ~1,7–1,9 MB sem JS. Com WebP e srcset isso cai para ~0,5 MB. Aceitável; só fica registrado.
4. **`seo.py`.**
   - `confere_assets` não reconhece `.avif` (nem `.mp4`) na regex `local`: se entrar AVIF, a referência quebrada passa muda. Acrescentar as extensões.
   - O `FAQPage` só é conferido se existir. Tirá-lo do JSON-LD não quebra o CI, mas quebra o contrato do `CLAUDE.md`.
   - O `ItemList` de 10 continua vindo do `build.py` em todas.
   - Se as fotos entrarem pelo `build.py`, vale um check novo: toda `<img>` de `s/img/home/` tem `width`, `height` e (fora da dobra) `loading="lazy"`.
5. **FAQ.** Nenhuma das 5 tem FAQ visível, e hoje o `build.py` emite `FAQPage` com 6 perguntas. Há dois caminhos:
   - **Recomendado:** manter `#duvidas` como `<details>` no fim, porque custa ~1 h e o FAQ é o texto que o assistente de IA cita.
   - Tirar o `FAQPage` do `build.py` e atualizar o `CLAUDE.md`.
   - A resposta "Já sou cliente" cita "a gaveta de cada produto" e precisa mudar para o vocabulário da proposta escolhida.
6. **Dados dos produtos.** O `build.py` ganha, por produto: manchete do PDF, itens 01–04, preço, foto, foco da foto, vídeo e demos. Tudo com `<!-- fonte: -->` para o juiz de veracidade, inclusive o que veio do PDF.
7. **Vídeos.** Vêm de `fada.corpfy.com` e `www.sistemadaescola.com.br` e só carregam no clique; o YouTube é link para fora. A promessa da página de privacidade se mantém (são domínios nossos, sem script de terceiro). Não colocar `<iframe>` do YouTube.
8. **Regras de marca a conferir.**
   - O Sistema da Escola não pode ter selo nem "foto de aluno" (BRIEFING). D e E põem fotos de crianças na primeira dobra. É preciso confirmar com a sessão Site escola se a regra vale só para as mini-telas.
   - A foto da Escola com texto gravado (B e D) pede um recorte sem texto.
   - As fotos substituem mini-telas que tinham o selo "ilustração". Se alguma foto for gerada ou ilustrativa, a honestidade pede o mesmo selo.
9. **`CLAUDE.md`.** Reescrever a seção "Estrutura da página": seções, FILTROS, o que sai (sala de controle, trilhas, motor, mini-telas), a pasta de mídia e o pipeline de imagem. Atualizar também o `llms.txt` se a descrição da home mudar.
10. **Peso que sai.** As mini-telas e o motor animado (fonte base64 ~12 KB, CSS de 3 designers) saem do `template.html`. O HTML deve emagrecer bem abaixo dos 220 KB e compensa parte das fotos.

## A · Catálogo

- **Esforço:** M (8–12 h + comum). É a mais linear: seções repetidas geradas por laço no `build.py`, pouco JS (revelar ao rolar e o filtro, que já existe hoje). Dá para aproveitar a lógica de FILTROS atual.
- **Risco:** baixo-médio. O risco é de produto, não técnico: 15,7k px no desktop e 18,5k px no celular.
- **SEO:** é a melhor. Os 10 produtos estão completos no HTML (9,3 mil caracteres), h1 com palavra-chave e uma seção por produto com h2 (14 h2). Falta o FAQ.
- **Peso:** a melhor primeira dobra (1 foto, 95 KB). O LCP é o h1. 24 lazy e 73 `width`.
- **A11y:** sem armadilha de teclado. O `scroll-snap-type: y proximity` no desktop (só sem movimento reduzido) pode "puxar" a rolagem: testar ou tirar. `:focus-visible` é tratado uma vez só: conferir o contraste do foco sobre as fotos.
- **Sem JS:** tudo aparece; o filtro some sem prejuízo.
- **Guardas:** passa.
- **O que joga fora:** `?para=` (o filtro existe mas não grava na URL, e repor isso custa ~1 h), FAQ, mini-telas, trilhas e sala de controle. Entrar e WhatsApp ficam.

## B · Órbita

- **Esforço:** G (16–22 h + comum).
  - A órbita com estado tem muitos detalhes: hover no desktop, toque no celular, parar ao focar, painel que troca de coluna, setas entre os 10, `#p-<slug>` e `history`.
  - Cada um desses comportamentos precisa ser testado em 4 larguras.
- **Risco:** médio-alto.
  - Abrir por hover gera ativação acidental.
  - Alvo em movimento é difícil para quem tem pouca precisão: ele para no hover e no foco, mas antes disso já está andando.
  - Animação contínua de mais de 5 s exige controle de pausa (WCAG 2.2.2). Há só um ponto de pausa no código: conferir se ele é visível.
- **SEO:** o conteúdo está no HTML (9,5 mil caracteres), mas `.js .b-paginas{display:none}`: com JS, as 10 páginas ficam escondidas até a interação. O Google indexa, mas dá menos peso a conteúdo oculto. Falta o FAQ.
- **Peso:** primeira dobra leve (o LCP é o h1), mas as 6 miniaturas de demonstração (205 KB) carregam no load sem `lazy`, embora estejam fora da dobra. É uma correção trivial.
- **Sem JS:** as 10 páginas aparecem embaixo, cada ícone é âncora. Bom.
- **Guardas:** passa.
- **O que joga fora:** o filtro `?para=` (perde de fato), FAQ, mini-telas e trilhas. No desktop, abrir um produto esconde o h1.

## C · Streaming

- **Esforço:** G (22–30 h + comum).
  - É o mockup mais pesado de JS: 113 KB, 71 botões, 38 `aria-expanded` e 10 `<template>`.
  - Inclui carrossel com barra de tempo e pausa, detalhe inline, vídeo no destaque e 6 fileiras com rolagem lateral e setas.
- **Risco:** alto.
  - Carrossel na primeira dobra.
  - Produto repetido em até 5 fileiras: Tab longo (130 `<img>`) e conteúdo duplicado.
  - Texto gravado nas fotos do destaque, competindo com o texto da página.
- **SEO:** **a pior.**
  - O texto de cada produto fica em `<template>`, fora do texto visível (3,9 mil caracteres, contra ~10 mil nas outras). O próprio `ux.md` reconhece.
  - Levar o texto para o HTML (`<details>` ou bloco sem JS) é obrigatório e, com a repetição nas fileiras, exige escolher uma fileira canônica para não duplicar.
- **Peso:** 12 fotos, 1,21 MB no load em 1366. As 5 `<picture>` do destaque não são lazy, e só 2 `<img>` têm `width` (CLS). O LCP real é a foto do destaque, de 98–127 KB em JPG.
- **A11y:** é a mais cuidadosa no papel: pausa, Esc devolve o foco, `aria-expanded` e `inert`. O contraste do texto sobre a foto do destaque precisa de medição com scrim.
- **Sem JS:** os pôsteres aparecem, mas sem o texto do produto.
- **Guardas:** passa.
- **O que joga fora:** `?para=` como URL (vira âncora de fileira), FAQ, mini-telas, trilhas e o motor do fecho.

## D · Revista

- **Esforço:** M (12–16 h + comum). O mosaico é CSS grid e a "página do produto" por cima é o mesmo conceito da gaveta `<dialog>` de hoje, incluindo a abertura por `#p-<slug>`. Reaproveitar a gaveta corta horas e resolve o foco.
- **Risco:** médio.
  - A sobreposição atual do mockup é `aria-modal` sem `<dialog>`, sem `inert` e sem trap de foco: o Tab escapa para a página de trás.
  - Os 20 `tabindex` merecem revisão.
- **SEO:** boa. Tudo no HTML (10,6 mil caracteres), h1 com palavra-chave. Falta o FAQ.
- **Peso:** 16 fotos, 1,32 MB no load (mosaico na dobra). Só 3 eager, sem `fetchpriority`, e **nenhuma `<img>` com `width`/`height`**, então há risco real de CLS. No celular o LCP é a foto grande (~118 KB).
- **Movimento reduzido:** coberto só no hover. O vídeo respeita.
- **Sem JS:** tudo aparece; o Entrar é `<details>`.
- **Guardas:** passa.
- **O que joga fora:** `?para=` (o índice tem a coluna "para quem", mas não filtra), FAQ, mini-telas e trilhas.

## E · Guiado

- **Esforço:** M (12–16 h + comum). Reaproveita a lógica de FILTROS e `?para=` do `build.py`, que hoje já ordena, conta e grava na URL.
  - Ganha 2 públicos novos (`obra`, `casa`), que pedem copy com fonte.
  - A barra fixa de WhatsApp no celular e o "também para" são simples.
- **Risco:** médio. O risco técnico é baixo; o de produto é o clique a mais antes de ver um produto.
- **SEO:** o conteúdo está todo no HTML (10,3 mil caracteres), mas fica oculto com JS até a escolha (`.js .pool{display:none}`), como em B.
  - O h1 "Qual é o seu negócio?" não diz o que a corpfy é. O `<title>` e a description precisam carregar a palavra-chave, ou o h1 vira "corpfy: dez produtos…" com a pergunta como h2 visual.
  - Falta o FAQ.
- **Peso:** **a pior primeira dobra hoje**: nenhuma `<img>` tem `lazy`, então as 25 fotos (1,86 MB) descem no load. É a correção mais fácil da lista: lazy em tudo menos os 6 cartões, com cartões em 480/800 px WebP. Isso deixa a dobra em ~150–250 KB (estimativa a partir do −71% medido). Tem `width` em 69 `<img>`.
- **A11y:** sem sobreposição, sem armadilha. Não define estilo de foco próprio (fica o padrão do Chrome, visível no escuro, mas fora do padrão da marca), e os cartões com foto precisam de scrim para o nome. Movimento reduzido está ok.
- **Sem JS:** tudo aparece em ordem (pergunta, Entrar, índice, 10 páginas), mas a página fica longa (17,8k / 23,4k px).
- **Guardas:** passa.
- **O que joga fora:** FAQ, mini-telas, trilhas e o motor. **Mantém e amplia** `?para=` e é a única que põe o WhatsApp do produto escolhido no topo e numa barra fixa.

## Recomendação técnica (opinião; quem escolhe é o Rodrigo)

**E (Guiado)**, com três correções que já entram no plano:

1. Lazy e WebP com srcset nas fotos.
2. h1 com o que a corpfy é, e a pergunta como destaque visual.
3. `#duvidas` mantido no fim.

O motivo é de engenharia e de conversão ao mesmo tempo:

- É a que mais **reaproveita** o que já funciona no `build.py` (FILTROS, `?para=`, contagem).
- Preserva o filtro que hoje alimenta links por público.
- Leva o lead ao WhatsApp do produto certo com a mensagem pronta.
- Funciona inteira sem JS.
- Os problemas medidos (peso e h1) são correções de poucas horas, não de arquitetura.

**Segunda opção: D (Revista)**, se a vitrine visual pesar mais que o funil. Ela exige trocar a sobreposição pela `<dialog>` atual e pôr `width`/`height` em todas as fotos.

**A** é a mais segura tecnicamente (melhor SEO e dobra mais leve), mas a página de 15–18 mil px é um custo de produto.

**Evitaria C:** é a mais cara, tem o pior SEO (`<template>`) e a dobra mais pesada depois de E sem correção. **Evitaria B**, que tem alvo em movimento e abre por hover, pelo risco de acessibilidade e de toque.
