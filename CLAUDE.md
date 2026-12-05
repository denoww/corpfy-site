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

## O que cada cartão leva (`index.html`, seção `#produtos`)
`<article class="card" style="--m:<cor>" data-publico="empresa|condominio|hospedagem|salao">` com
`.card__logo` (`assets/marcas/<slug>.svg`, `alt=""`), `.card__nome` (h3), `.card__desc` e
`.card__acoes` com 3 ações, cada uma com `aria-label` que começa pelo texto visível e diz o produto:
1. **Conhecer** (`.btn--marca`) → site do produto, nova aba;
2. **Chamar no WhatsApp** (`.btn--wa`) → `wa.me/5562985673142?text=` do contrato, nova aba;
3. **Entrar** (`.btn--link`) → `https://<sub>.corpfy.com/logar`, mesma aba; no Seevia é
   "Baixar o app (Android)" (Google Play).
Exceção beleza: selo "Novo", WhatsApp é o botão principal e "Conhecer" vira secundário
(`.btn--sec`) enquanto o site está em construção.
JS (inline, mínimo): chips de filtro (`aria-pressed`, `hidden`, status para leitor de tela) e o
WhatsApp flutuante (IntersectionObserver). Sem JS: os 9 cartões aparecem, os chips somem, o
flutuante fica visível no celular.
Auditoria: o runner Playwright da integração (snippet do ux.md) mede 320/360/412/768/1024/1440,
teclado, foco encoberto e sem-JS; o teto é o topo do 1º cartão ≤ 600px em 360×740.
