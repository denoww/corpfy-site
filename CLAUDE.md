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
  rótulo. No tema escuro é `#0B7A6D` (branco 5,23:1; a forma fica ≥ 3:1 contra #121212 e #1C1C1C). O `#25D366` oficial com branco dá 1,98:1. O vendeaqui (`#15803D`) também é verde, mas só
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
- **Hero:** rótulo "9 produtos · 1 motor · desde 2012", H1 único, "Já é cliente?" → `#entrar`.
  O motor é uma peça **WebGL puro** (`s/js/motor.js`, `defer`, sem biblioteca/CDN, ~6 KB gzip): núcleo
  verde pulsando, 9 produtos em 3 órbitas 3D com brilho na cor da marca, linhas de energia e campo
  de partículas; hover/toque mostra o nome (`.motor__dica`). Produtos e cores vêm de `ul.motor__lista`
  (`.sr`, do mais novo ao mais antigo, SC por último); `div.motor__palco role="img"` tem o aria-label.
  **Fallback:** o `svg.motor__estatico` equivalente fica na tela sem JS/sem WebGL/contexto perdido;
  o JS só põe `.motor--gl` (troca SVG→canvas) se o 1º quadro sair. Movimento reduzido = 1 quadro
  parado; pausa fora da tela (IntersectionObserver) e com aba oculta; DPR ≤ 2. ☠️ Atribuir
  `canvas.width` limpa o canvas mesmo com o mesmo valor — `mede()` só mexe se mudou (senão o quadro
  parado some). Testar: `google-chrome --headless=new --use-gl=swiftshader --enable-unsafe-swiftshader
  --enable-webgl --ignore-gpu-blocklist`; `figure.motor[data-motor]` diz `gl` ou `svg`.
- **`#numeros`:** manchete h2 "8 produtos em 6 meses, sobre um motor de 2012." + 9 · 1 · 8 · 6.
- **`#tese`:** 4 princípios + `.herda` ("Sobre o que um produto novo nasce"; o que o motor
  faz é descrito de forma genérica, sem citar o Seu Condomínio).
- **`#portfolio`:** chips `.chip[aria-pressed]` + `#dir-total[role=status]` + 9
  `article.card#p-<slug>[data-publico][style=--m:<cor>]`: `img.card__logo` (`alt=""`; Seu Condomínio
  com `.card__logo--tile`, fundo branco), `.card__corpo` (h3 + `.card__desc` = `description` do
  `ItemList`), `ul.card__meta` (`.tag--cat`, `.tag--ano`, `.tag--status[data-status=no-ar|novo|piloto]`),
  `.card__acoes`: Conhecer (nova aba), WhatsApp (nova aba), Entrar + subdomínio (mesma aba;
  Seevia = "App Android"). Ordem: do mais novo ao mais antigo; o Seu Condomínio é um produto como os outros (fica por último). ⛔ Pedido do Rodrigo (04/12/2026): NÃO dizer que o motor é o Seu Condomínio nem que a empresa é "a mesma do Seu Condomínio" — o motor é genérico ("motor próprio, primeira linha em 2012").
- **Rodapé:** `nav#entrar` = uma lista só, cada produto com o nome (→ site) e Entrar (→ `/logar`).
- ⚠️ Status verdadeiro: reservarhospedagem é **Em piloto** (llms do produto), nunca "No ar".
**JS inline** (sem ele tudo aparece; `html.no-js` esconde chips e tema): tema (`localStorage['cf-tema']`,
anti-flash no `<head>`), menus, filtro, flutuante (IntersectionObserver; some perto do rodapé e,
< 480px, vira círculo só com ícone). **Movimento** (2º `<script>` inline + bloco "movimento" no fim do
`<style>`): reveal ao rolar, contagem dos números, FLIP do filtro, fio da `#linha`. ☠️ Nunca pode
deixar conteúdo invisível: sem JS/reduced-motion nada esconde; `.js:not(.mo)` mostra tudo em 1,5 s
se o script não chegar; observer mudo em 1,5 s, robô/headless ou script atrasado = tudo visível sem
transição (`mo0`); e uma varredura no scroll/load mostra tudo que já está acima do fim da tela.
Por isso o print headless sai sem animação (é o caminho robô); teste de usuário real = Playwright
com `navigator.webdriver=false`. Ícones da tese/herda/passos: SVG inline `.cf-ico` (o ponto verde
`.cf-ico__n` é o núcleo do motor). Menu/Entrar abertos: o véu é a sombra gigante do painel
cortada por `clip-path` (um `position:fixed` dentro do `.topo` quebraria com `backdrop-filter`). Teste/print do tema:
`index.html?tema=escuro|claro` (força sem gravar), com `google-chrome --headless=new
--virtual-time-budget=7000 --screenshot=… file://…/index.html?tema=escuro`.
