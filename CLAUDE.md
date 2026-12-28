# corpfy-site — playbook

Vitrine multiproduto **www.corpfy.com**: uma página só, em três línguas (pt na raiz, `/en/` e `/es/`), estática, no GitHub Pages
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

## Idiomas (27/12/2026, pedido do Rodrigo: abrir na língua do aparelho)
- **O português é a fonte.** `build.py` gera `index.html`, `en/index.html` e `es/index.html`. No template, texto vai entre
  `[[...]]`; no `build.py`, por `T('...')`. A tradução fica em `tools/home/idiomas.py`, com a frase em português como chave:
  **frase nova ou mudada sem tradução derruba o build** e ele lista o que falta. Inglês dos EUA, espanhol da Colômbia com "tú",
  termos do glossário do ERP (`config/i18n/glossario/`). fr/it só quando o Rodrigo liberar.
- **`assets/idioma.js`** (molde do baterponto-site), síncrono no `<head>`, DEPOIS dos `<link hreflang>`. Ordem: `?lang=xx` >
  escolha gravada > `navigator.languages` > en. Robô nunca é redirecionado. A escolha fica em `localStorage` `cf_idioma`
  como `<escolha>|<idioma do aparelho na hora>` e **vai** para a página dela; só vale enquanto o aparelho estiver no mesmo
  idioma. ☠️ Até 28/12/2026 a escolha gravada fazia o script **não redirecionar**: quem clicou EN uma vez e voltava em
  www.corpfy.com caía em português, e quem clicou PT num aparelho em inglês ficava preso no português mesmo trocando o
  idioma do aparelho (valor antigo, só `pt`, agora é ignorado). A `404.html` repete a regra: mudou uma, mude a outra.
  Seletor no topo e no rodapé (`data-idioma`), que mantém `?para=`/`?p=`.
- SEO: canonical para a própria página, hreflang recíproco nas quatro (`x-default` = en) e no sitemap. O `seo.py` confere a
  reciprocidade, o `lang` da pasta e português esquecido em página en/es.
- Escritas à mão nas três línguas: `privacidade/`, `en/privacy/`, `es/privacidad/` (mudou uma, mude as três). A `404.html` é
  uma só e troca o texto por JS. Imagem de compartilhamento: `s/img/og.png` (pt), `og-en.png`, `og-es.png`.
- Só o baterponto tem site em en/es (`site_lang` no produto); nos outros, a página diz que o site está em português. Quando
  outro produto traduzir o site, acrescente o `site_lang` dele. O `/logar` não aceita idioma pela URL.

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
  `https://www.corpfy.com/`, `og:*`, JSON-LD com `Organization` + `ItemList` com um item por página de produto do HTML (`<article class="prod" id="p-<slug>">`; nada de número cravado desde 26/12/2026) e `numberOfItems` igual +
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
**Sistema da Escola** (18/12/2026, insumos da sessão Site escola): regras do `BRIEFING.md` do repo `sistemadaescola-site` mandam — sem selo de estágio (`st=None`: sem selo, sem linha "Situação", fora das trilhas), sem ano (nem na linha do tempo do `llms.txt`, nem em contagem de "lançados em 2026" — a sala de controle mostra só produtos e motor), sem preço ("Orçado no WhatsApp"), nada de boleto, contagem de presentes ou GPS. Foto: só imagem GERADA que www.sistemadaescola.com.br já publica (as crianças do "Colégio Exemplo"), nunca aluno ou escola real; a foto vem da constante `FOTO_ESCOLA` do `build.py`. Entrar = `app.sistemadaescola.com.br/logar` (domínio próprio; não é `*.corpfy.com`, então o guarda não o cobre). Produto novo: título, h1, contagens, catálogo, FAQ e JSON-LD saem de `len(P)`; é só acrescentar o dict em P (e o slug nos públicos de `FILTROS` que fizer sentido).
Mudou um produto? Atualize o cartão, o `ItemList` do JSON-LD e o `llms.txt` juntos.

## Estrutura da página (`index.html`, "Guiado", proposta E aprovada pelo Rodrigo em 26/12/2026)
⚠️ **O `index.html` é GERADO**: edite `tools/home/template.html` (HTML/CSS/JS), `tools/home/build.py`
(produtos `P`, públicos `FILTROS`, FAQ, JSON-LD, links) e `tools/home/imagens.py` (fotos), e rode
`python3 tools/home/build.py`. Editar o `index.html` à mão = perder na próxima geração.
`tools/` não é publicado (`_config.yml`) nem entra no `seo.py`. Tema escuro só. Sistema visual = `tools/propostas/home-v2/sistema.css`
(tokens `--cf-*`), copiado no template só com as peças usadas. Decisão, parecer e protótipo: `tools/propostas/home-v2/`.

Ordem: `header.topo` → `#inicio` (h1 + pergunta + cartões + `#painel-entrar`) → índice "Por negócio" (só sem JS) →
`#escolhido` (só com JS) → `#pool` (as páginas de produto) → `#todos` (catálogo) → `#duvidas` → fecho → `footer.rp` (com `nav#entrar`).
- **Header:** logo, nav (Qual é o seu negócio? · Ver todos · Dúvidas · Blog, só no desktop), **Entrar** =
  `<details class="em">` com um destino por produto de P (rótulo e linha de baixo de `acesso(p)`), WhatsApp. Depois de
  uma escolha, o WhatsApp do topo passa a levar a mensagem do produto principal ("WhatsApp · Sistema da Escola").
- **`#inicio`:** h1 único = "Dez produtos de software sobre um motor" (capa do PDF; o número é `len(P)` por extenso), lede,
  e a pergunta "Qual é o seu negócio?" (h2) sobre os cartões: um por público de `FILTROS` (foto, até 3 ícones, nomes), mais
  "Já sou cliente" (abre `#painel-entrar` com os acessos; Esc fecha) e "Ver todos". Os 3 primeiros cartões carregam já
  (o 1º com `fetchpriority="high"`); o resto é `loading="lazy"`.
- **Escolha (JS):** cartão/chip `data-para` → `?para=<chave>` (replaceState; canonical segue `/`); `?p=<slug>` e `#p-<slug>`
  abrem um produto só. A escolha MOVE os `article.prod` do `#pool` para `#escolhido`: o 1º slug do público = página grande
  (com demos), o 2º e o 3º = "Também para …" compactos, os demais = links "Também:". No celular aparece a barra fixa de
  WhatsApp do produto principal. Foco vai para o título da escolha. Chaves antigas de `?para=` seguem valendo.
- **Sem JS:** tudo aparece em ordem (cartões → painel Entrar → índice "Por negócio" → as páginas de produto → catálogo).
  O `#pool` só some com `html.js`; nenhum texto de produto depende de JS.
- **Página de produto** (formato do PDF): foto com tinta da cor do produto, selo de categoria, mini-foto, play (vídeo dos
  nossos domínios só carrega no clique; YouTube é link para fora, sem iframe), ícone, nome, "Para quem", selo de estado
  (Sistema da Escola sem selo), manchete, parágrafo e itens 01–04 do PDF, preço e WhatsApp | Site | Entrar.
  Campos opcionais em P: `manchete`, `lede`, `itens`, `foto`, `foco`, `mini`, `video`, `demos`, `acesso_rot`/`acesso_sub`
  (ex.: Seevia = "Baixar" / "Google Play"; padrão "Entrar" + host).
- **Fotos:** originais em `tools/propostas/home-v2/midia/` (e `FOTO_ESCOLA`); o `imagens.py` gera WebP q75 em
  `s/img/home/<nome>-<largura>.webp` (480/800/1200, sem ampliar), toda `<img>` com `width`/`height`, e apaga o que não
  for mais usado. Fora da escolha, as fotos do `#pool` pedem a menor variante (`sizes="1px"`, a mesma do catálogo) e o
  `sizes` real volta quando a página aparece — sem isso o Chrome baixava as de 1200 px escondidas.
- **`#todos`:** um cartão por produto (foto, ícone, categoria, descrição, WhatsApp e acesso). **`#duvidas`:** `<details>`
  com o mesmo texto do `FAQPage`. Fecho: "Não sabe qual produto serve para você?" + WhatsApp geral.
- **Rodapé:** acessos por produto, Blog · Privacidade · Portfólio em PDF (`portfolio/corpfy-portfolio.pdf`, com `download`).
- Movimento: só entrada suave dos cartões e da escolha; `prefers-reduced-motion` desliga tudo. Foco visível verde.
- ⛔ O motor é genérico ("motor próprio, primeira linha em 2012"): NUNCA dizer que é o Seu Condomínio.
- Saiu na troca: mini-telas, sala de controle, trilhas, "Como nasce", "O próximo produto", gaveta e o fecho animado do motor
  (estão no histórico do git, commit anterior a esta home).
