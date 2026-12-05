# corpfy-site — playbook

Vitrine multiproduto **www.corpfy.com**: uma página só (pt-BR), estática, no GitHub Pages
(`denoww/corpfy-site`). O lead entende em 5 s o que é, acha o produto dele e chama no WhatsApp,
ou clica Entrar se já é cliente. Contrato de origem: 04/12/2026 (9 cartões, tokens `--cf-*`).

## Deploy
**Deploy = `git push` no `main`.** O Pages publica direto (~1 min + cache). Conferir:
`diff <(curl -s https://www.corpfy.com/index.html) index.html && echo "prod == HEAD"`

⛔ **Ainda SEM domínio próprio e SEM arquivo `CNAME`.** Quem liga o domínio é a sessão
principal: configura o DNS, define a variável do repo `CORPFY_CNAME_LIBERADO=1`, commita o
`CNAME` (`www.corpfy.com`) e então pode remover a trava (e) do `guarda.yml`. Depois disso, ligar
o ping do IndexNow (copiar `indexnow.py` e o passo do `seo.yml` do `baterponto-site`).
A chave `7b3e9c1a4f6d24b8e0a5c7d9f1234567.txt` fica na raiz: não apagar nem renomear.
⚠️ A `404.html` usa caminho RELATIVO (`s/img/...`), igual à home: funciona no github.io e na raiz
do domínio; numa URL funda (`/a/b/c`) o logo some (`onerror`), mas a página e os botões seguem.

## Logo e cor da corpfy
- **Logo é PLACEHOLDER** (04/12/2026), em caminhos FIXOS: `s/img/corpfy-logo.svg`,
  `s/img/corpfy-logo-negativo.svg`, `s/img/favicon.svg`. Para trocar o logo, troque os arquivos;
  o HTML (header, rodapé, favicon, JSON-LD `logo`) não muda. ⚠️ O `s/img/og.png` (1200×630) foi
  gerado com o placeholder: **regere quando o logo final chegar**.
- **Cor = verde Spotify `--cf-marca:#1DB954`.** Branco sobre ele dá 2,59:1 e REPROVA: só entra como
  destaque/ícone ou fundo com texto escuro `--cf-marca-texto:#121212` (7,24:1). Botão de ação com
  texto branco usa `--cf-acao:#117A37` (5,44:1 no #fff; 4,99:1 no #f5f5f7).
- **WhatsApp ≠ corpfy:** o `--cf-wa` era #1A7F4B, quase idêntico ao `#117A37`. Virou o
  verde-petróleo do próprio WhatsApp, `#075E54` (7,67:1; 7,04:1 no #f5f5f7), sempre com ícone +
  rótulo. O `#25D366` oficial com branco dá 1,98:1. O vendeaqui (`#15803D`) também é verde, mas só
  aparece dentro do cartão dele, junto do nome.

## Guardas (CI)
- `guarda.yml`: `.whatsapp` é a fonte do número (5562985673142); todo `wa.me` e o `telephone`
  do JSON-LD batem com ele; todo `https://<sub>.corpfy.com/logar` usa só `beleza condominio
  baterponto atendeaqui vendeaqui acompanhaobra hospedagem tv`; CNAME proibido até liberar; copy.
- `seo.yml` → `.github/scripts/seo.py`: title ≤ 60, description ≤ 155, um `<h1>`, canonical
  `https://www.corpfy.com/`, `og:*`, JSON-LD com `Organization` + `ItemList` de 9 produtos +
  `FAQPage` (cada pergunta tem de existir no texto visível), `llms.txt`, todo arquivo local
  referenciado existe em disco (inclusive og:image e logo do JSON-LD), sitemap gerado.
  Rode na mão: `python3 .github/scripts/seo.py --check`.

## Regra de copy (absoluta)
pt-BR, sem jargão, **sem emoji, sem ponto de exclamação, sem promessa que não existe** (nada de
número de clientes ou anos não publicados nos sites dos produtos). Grafia do registry: Seu
Condomínio, baterponto, atendeaqui, acompanhaobra, vendeaqui, reservarhospedagem, Corpflix,
Seevia, beleza; **corpfy sempre minúsculo**. O `seo.py --copy` reprova o que conseguir ver.
Os comentários `<!-- fonte: ... -->` ao lado de cada frase são do redator, para o juiz de
veracidade: frase nova sem fonte não entra. O beleza não promete nenhuma funcionalidade (MVP
não implementado); o Seevia só diz o que o roadmap do app dá como feito.
Mudou um produto? Atualize o cartão, o `ItemList` do JSON-LD e o `llms.txt` juntos.

## Estrutura da página (`index.html`, venture studio, 04/12/2026, volta 2 do juiz)
Ordem: `#topo` → `#inicio` → `#numeros` → `#tese` → `#como` → `#portfolio` → `#linha` → `#proximo` →
`#duvidas` → rodapé. Abre como estúdio (tese e "como nasce") antes do catálogo.
- **Header:** logo, nav (≥1024px; no celular `<details class="menu">`), **Entrar** =
  `<details class="entrar-menu">` com os 8 `/logar` + Seevia (funciona sem JS; JS fecha com Esc,
  clique fora e abre um menu por vez), WhatsApp (≥1024px), `button.tema-btn[aria-pressed]`.
- **Hero:** rótulo "9 produtos · 1 motor · desde 2012", H1 único, motor SVG `aria-hidden`
  (rótulos ≥13px no desktop; no celular `ol.motor__nomes` com os 9 nomes). "Já é cliente?" → `#entrar`.
- **`#numeros`:** manchete h2 "8 produtos em 6 meses, sobre um motor de 2012." + 9 · 1 · 8 · 6.
- **`#tese`:** 4 princípios + `.herda` ("O que um produto novo já herda no dia 1"; o que o motor
  faz é atribuído só ao Seu Condomínio).
- **`#portfolio`:** chips `.chip[aria-pressed]` + `#dir-total[role=status]` + 9
  `article.card#p-<slug>[data-publico][style=--m:<cor>]`: `img.card__logo` (`alt=""`; Seu Condomínio
  com `.card__logo--tile`, fundo branco), `.card__corpo` (h3 + `.card__desc` = `description` do
  `ItemList`), `ul.card__meta` (`.tag--cat`, `.tag--ano`, `.tag--status[data-status=no-ar|novo|piloto]`),
  `.card__acoes`: Conhecer (nova aba), WhatsApp (nova aba), Entrar + subdomínio (mesma aba;
  Seevia = "App Android"). Ordem: Seu Condomínio, depois do mais novo ao mais antigo.
- **Rodapé:** `nav#entrar` = uma lista só, cada produto com o nome (→ site) e Entrar (→ `/logar`).
- ⚠️ Status verdadeiro: reservarhospedagem é **Em piloto** (llms do produto), nunca "No ar".
**JS inline** (sem ele tudo aparece; `html.no-js` esconde chips e tema): tema (`localStorage['cf-tema']`,
anti-flash no `<head>`), menus, filtro, flutuante (IntersectionObserver). Motor: o 1º quadro já
mostra os 9 nós; anima só com JS e sem `prefers-reduced-motion`. Teste/print do tema:
`index.html?tema=escuro|claro` (força sem gravar), com `google-chrome --headless=new
--virtual-time-budget=7000 --screenshot=… file://…/index.html?tema=escuro`.
