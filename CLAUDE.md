# corpfy-site — playbook

Vitrine multiproduto **www.corpfy.com**: uma página só (pt-BR), estática, no GitHub Pages
(`denoww/corpfy-site`). O lead entende em 5 s o que é, acha o produto dele e chama no WhatsApp,
ou clica Entrar se já é cliente. Contrato de origem: 04/12/2026 (9 cartões, tokens `--cf-*`). **10 produtos desde 18/12/2026** (entrou o Sistema da Escola).

## Deploy
**Deploy = `git push` no `main`.** O Pages publica direto (~1 min + cache). Conferir:
`diff <(curl -s https://www.corpfy.com/index.html) index.html && echo "prod == HEAD"`

**Domínio próprio no ar: `www.corpfy.com`** (arquivo `CNAME` na raiz; não apagar). O apex
`corpfy.com` tem os registros A/AAAA do GitHub Pages e redireciona para o `www`. **HTTPS
obrigatório** ligado no Pages. Search Console do domínio `corpfy.com` verificado, com o
`sitemap.xml` enviado. A variável do repo `CORPFY_CNAME_LIBERADO=1` está definida, então a trava
(e) do `guarda.yml` passa; pode ser removida de vez. Falta ligar o ping do IndexNow (copiar
`indexnow.py` e o passo do `seo.yml` do `baterponto-site`).
A chave `7b3e9c1a4f6d24b8e0a5c7d9f1234567.txt` fica na raiz: não apagar nem renomear.
A `404.html` é tema escuro só, como a home. ⚠️ Ela usa caminho RELATIVO (`s/img/...`), igual à home: funciona no github.io e na raiz
do domínio; numa URL funda (`/a/b/c`) o logo some (`onerror`), mas a página e os botões seguem.

A `404.html` não é indexada, mas os links dela são seguidos (`follow`): o crawler reencontra as páginas boas.
A `privacidade/index.html` afirma que o site não carrega analytics, pixel, fonte nem script de terceiro
(conferido em 09/12/2026): no dia em que entrar GA4 ou similar, ela muda NO MESMO COMMIT.

## Logo e cor da corpfy
- **Logo é PLACEHOLDER** (04/12/2026), em caminhos FIXOS: `s/img/corpfy-logo.svg`,
  `s/img/corpfy-logo-negativo.svg`, `s/img/favicon.svg`. Para trocar o logo, troque os arquivos;
  o HTML (header, rodapé, favicon, JSON-LD `logo`) não muda. O `s/img/og.png` (1200×630, tema escuro #121212, H1 atual + logo 08e) foi
  regerado em 05/12/2026 com o placeholder: **regere quando o logo final chegar**.
- **Cor = verde Spotify `--cf-marca:#1DB954`.** Branco sobre ele dá 2,59:1 e REPROVA: só entra como
  destaque/ícone ou fundo com texto escuro `--cf-marca-texto:#121212` (7,24:1). Botão de ação com
  texto branco usa `--cf-acao:#117A37` (5,44:1 no #fff; 4,99:1 no #f5f5f7).
- **WhatsApp ≠ corpfy:** o `--cf-wa` era #1A7F4B, quase idêntico ao `#117A37`. Virou o
  verde-petróleo do próprio WhatsApp, `#075E54` (7,67:1; 7,04:1 no #f5f5f7), sempre com ícone +
  rótulo. No tema escuro é `#0B7A6D` (branco 5,23:1; a forma fica ≥ 3:1 contra #121212 e #1C1C1C). O `#25D366` oficial com branco dá 1,98:1. O vendeaqui (`#15803D`) também é verde, mas só
  aparece dentro do cartão dele, junto do nome.

## Guardas (CI)
- `guarda.yml`: `.whatsapp` é a fonte do número (556293043053); todo `wa.me` e o `telephone`
  do JSON-LD batem com ele; todo `https://<sub>.corpfy.com/logar` usa só `fada condominio
  baterponto atendeaqui vendeaqui acompanhaobra hospedagem tv`; CNAME proibido até liberar; copy.
- `seo.yml` → `.github/scripts/seo.py`: title ≤ 60, description ≤ 155, um `<h1>`, canonical
  `https://www.corpfy.com/`, `og:*`, JSON-LD com `Organization` + `ItemList` de 10 produtos (`N_PRODUTOS`) +
  `FAQPage` (cada pergunta tem de existir no texto visível), `llms.txt`, todo arquivo local
  referenciado existe em disco (inclusive og:image e logo do JSON-LD), sitemap gerado.
  Rode na mão: `python3 .github/scripts/seo.py --check`.

## Regra de copy (absoluta)
pt-BR, sem jargão, **sem emoji, sem ponto de exclamação, sem promessa que não existe** (nada de
número de clientes ou anos não publicados nos sites dos produtos). Grafia do registry: Seu
Condomínio, baterponto, atendeaqui, acompanhaobra, vendeaqui, reservarhospedagem, Corpflix,
Seevia, Fada; **corpfy sempre minúsculo**. O `seo.py --copy` reprova o que conseguir ver.
Os comentários `<!-- fonte: ... -->` ao lado de cada frase são do redator, para o juiz de
veracidade: frase nova sem fonte não entra. Eles vivem SÓ no `tools/home/` (template e `build.py`): o
`sem_notas()` tira todo comentário de HTML, CSS e JS ao gerar (12/12/2026). ⛔ Nas páginas escritas
à mão (`404.html`, `privacidade/`) não ponha comentário: nota interna vem para este arquivo. A Fada (ex-beleza, renomeada em 05/12/2026; marca e robô são um só,
`fada.corpfy.com`, com `beleza.corpfy.com` no ar como espelho sem 301) só diz a frase do cartão;
os projetos sob medida são "projetos sob medida da Fada", sem detalhar. Slug interno segue `beleza`
(`mk-beleza`, `p-beleza`, `t-beleza`, `assets/marcas/beleza.svg`); o Seevia só diz o que o roadmap do app dá como feito.
**Sistema da Escola** (18/12/2026, insumos da sessão Site escola): regras do `BRIEFING.md` do repo `sistemadaescola-site` mandam — sem selo de estágio (`st=None`: sem selo, sem linha "Situação", fora das trilhas), sem ano (nem na linha do tempo do `llms.txt`, nem em contagem de "lançados em 2026" — a sala de controle mostra só produtos e motor), sem preço ("Orçado no WhatsApp"), mini-telas só portão/chamada/boletim (nada de boleto, foto de aluno, contagem de presentes ou GPS). Entrar = `app.sistemadaescola.com.br/logar` (domínio próprio; não é `*.corpfy.com`, então o guarda não o cobre). Produto novo: o motor do fecho usa `nomes.length` (antes eram 9 cravados no JS).
Mudou um produto? Atualize o cartão, o `ItemList` do JSON-LD e o `llms.txt` juntos.

## Estrutura da página (`index.html`, "Vitrine viva" + fecho do Manifesto, 05/12/2026)
⚠️ **O `index.html` é GERADO**: edite `tools/home/template.html` (HTML/CSS/JS) e
`tools/home/build.py` (produtos, mini-telas, FAQ, JSON-LD, links) e rode
`python3 tools/home/build.py`. Editar o `index.html` à mão = perder na próxima geração.
`tools/` não é publicado (`_config.yml`) nem entra no `seo.py`. Tema escuro só (sem botão de tema).

Ordem: `header.topo` → `#inicio` → `#janelas` → `#trilhas` → `#como` → `#proximo` → `#duvidas` →
`#manifesto` → `#motor` → `footer.rp` (com `nav#entrar`).
- **Header:** logo 08e (`s/img/corpfy-logo-negativo.svg`), nav (desktop), **Entrar** =
  `<details class="em">` com os 8 `/logar` + Seevia (Google Play), WhatsApp.
- **`#inicio`:** H1 único "Nove produtos, nove janelas. Escolha a sua." + 2 caminhos (Entrar / WhatsApp).
  "Entrar no meu produto" (`data-abre-entrar`) abre o menu Entrar do topo; sem JS vai para `#entrar` no rodapé.
- **`#janelas`:** "sala de controle" (9 · 1 · 8 · set 2012 + relógio local), filtro "Para quem é"
  (barra presa sob o topo; no celular, linha única que rola de lado). A lista `FILTROS` do `build.py` manda:
  ordem de cada público (o 1º vira a janela grande), contagem do chip e `data-pub`. Filtrar ESCONDE (`hidden`)
  e reordena o DOM (ordem visual = Tab), anima (FLIP, só sem movimento reduzido), rola até o resultado se ele
  estiver abaixo de 55% da tela ou já tiver passado, e grava `?para=<público>` (replaceState; canonical segue `/`).
  Com 3 produtos, no desktop, a grade vira 8+4 (`.mosaico.tres`). "Todos" segue a ordem de P (Fada grande). 9 `article.jan#p-<slug>`
  com mini-telas ILUSTRATIVAS (dados de exemplo, selo "ilustração") que trocam a cada 7 s.
  Troca = regra GLOBAL (`@keyframes troca`): quadro opaco com corte seco de `visibility` (só um quadro na
  tela por vez, sem fantasma) e o miolo apaga/acende 0,5 s em volta do corte (`miolo`). Sem ruído/scanline.
  Selo no topo à direita nas 9, também no celular (a barra de título reserva `--ilu`); piso de texto `--piso`
  (8 px numa tela de 170 px). Cada designer tem seu bloco de CSS (`designer1/2/3`) e de HTML no `build.py`.
  Clicar abre a **gaveta** (`<dialog>`) com descrição, ficha e Conhecer/WhatsApp/Entrar; sem JS
  a `.info` aparece embaixo de cada janela. `#p-<slug>` na URL abre a gaveta daquele produto
  (`?para=condominio#p-seevia` filtra e abre; a gaveta anda só entre os filtrados, "Produto 2 de 5").
- **`#trilhas`:** Em piloto (reservarhospedagem) · Novo (Fada) · No ar (7).
- **`#manifesto` + `#motor`** (fecho trazido da versão Manifesto): 3 frases-manifesto com ponto
  verde e, em seguida, seção de 280vh com palco sticky em SVG: 9 pontos verdes se juntam no núcleo
  e os 9 produtos entram em 3 órbitas, sob "UM MOTOR.". Fonte condensada "Manifesto" embutida
  (woff2 base64, ~12 KB). **Movimento reduzido e headless/robô (`navigator.webdriver`) = quadro
  final parado e seção com altura normal (`.motor--parado`)**; `?anim` força o caminho de usuário
  no headless e `?anim&ir=0.5` rola até essa fração do fecho (para print).
- ⛔ O motor é genérico ("motor próprio, primeira linha em 2012"): NUNCA dizer que é o Seu Condomínio.
