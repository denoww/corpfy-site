#!/usr/bin/env python3
"""Gera o sitemap e trava os invariantes de SEO e de copy da vitrine www.corpfy.com.

Molde: `baterponto-site/.github/scripts/seo.py` (mesma doutrina), adaptado a uma landing
MULTIPRODUTO: em vez de um nó de produto com preço, a home declara um `ItemList` com os 9
sistemas, cada um com nome e url.

Roda no CI (.github/workflows/seo.yml) e também na mão:

    python3 .github/scripts/seo.py            # gera sitemap + confere (sem rede)
    python3 .github/scripts/seo.py --check    # só confere, não escreve
    python3 .github/scripts/seo.py --http     # confere também se cada <loc> é 200 sem redirect
    python3 .github/scripts/seo.py --copy     # SÓ a regra de copy (usado pelo guarda.yml)

⚠️ Vive em `.github/` de propósito: o GitHub Pages não publica esse diretório.

## A decisão que mata uma classe inteira de bug
O `<loc>` de cada página é o **próprio canonical dela**, lido do HTML. Página com `noindex`
fica fora do sitemap.
"""
from __future__ import annotations

import datetime as dt
import html as H
import json
import os
import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
BASE = 'https://www.corpfy.com/'
HOMES = {BASE, BASE + 'en/', BASE + 'es/'}  # a mesma home em três línguas (tools/home/idiomas.py)
# Palavras que só existem em português: numa página en/es são texto que ficou sem traduzir.
SO_PT = re.compile(r'\b(quem|preço|n[ãa]o|voc[êe]s?|uma|com|em|seu|sua|pelo|pela|ao|à|às|é|são|você|também|'
                   r'\w+(ção|ções|ões|ão|nh[oa]s?))\b', re.I)
PODE_PT = re.compile(r'Sistema da Escola|Seu Condomínio|Colégio Exemplo|Português|[\w-]+(\.[\w-]+)+(/[\w-]*)*')
# O número de produtos NÃO é cravado aqui: a home é gerada de len(P) no tools/home/build.py, e o
# ItemList tem de bater com as páginas de produto do HTML visível (<article ... id="p-<slug>">).
# Produto novo entra no build.py e este check acompanha sozinho.
TIPOS_PRODUTO = {'SoftwareApplication', 'Product', 'Service'}

# Assets que o DESIGNER ainda vai entregar (contrato, assets/corpfy/*). Enquanto faltarem,
# viram AVISO, não erro — o esqueleto precisa passar. ⚠️ Esvazie esta lista quando o designer
# entregar: a partir daí asset faltando volta a ser erro, que é o certo (imagem que não existe
# não quebra nada visível, só some).
PENDENTES_DO_DESIGNER: set[str] = set()  # designer entregou assets/corpfy/* em 04/12/2026

# Copy que não pode existir em página pública (contrato: sem promessa falsa, sem prova social
# inventada). A frase honesta NEGA a promessa, então há detector de negação antes do trecho.
PROIBIDAS = [
    ('prova social inventada',
     r'(mais\s+de|j[áa]\s+s[ãa]o|atendemos|usado\s+por|confiam|\+\s*)\s*\d[\d.]*\s*(mil\s+)?'
     r'(empresas|clientes|usu[áa]rios|condom[íi]nios|sal[õo]es|neg[óo]cios)\b'),
    ('anos de mercado não publicados',
     r'\b(h[áa]\s+)?\d+\s+anos\s+(de\s+mercado|no\s+mercado|de\s+experi[êe]ncia)'),
    ('métrica de acurácia ou disponibilidade',
     r'\d{2}[,.]?\d*\s*%\s*(de\s*)?(acerto|precis[ãa]o|uptime|disponibilidade)|99[,.]9'),
    ('garantia absoluta',
     r'garantimos que|100%\s*(seguro|garantido|livre)|nunca\s+falha|zero\s+risco'),
    ('login único que não existe',
     r'(um|uma)\s+(s[óo]\s+)?(login|senha|conta)\s+(para|pra)\s+(todos|tudo)'),
    ('marcador de rascunho',
     r'\[A VALIDAR|\[INSERIR|\[TODO|R\$\s*_+|XXX+|lorem ipsum'),
]
NEGADORES = re.compile(r'\b(n[ãa]o|ningu[ée]m|nunca|nenhum[ao]?|jamais|sem)\b[^.\n]{0,60}$', re.I)

# Grafia das marcas (registry): estas são SEMPRE minúsculas. Case-sensitive de propósito.
GRAFIA_ERRADA = re.compile(
    r'\b(Corpfy|CORPFY|Baterponto|BaterPonto|Atendeaqui|AtendeAqui|Vendeaqui|VendeAqui|'
    r'Acompanhaobra|AcompanhaObra|Reservarhospedagem|ReservarHospedagem)\b')
# Emoji e pictogramas (contrato: sem emoji). Faixas Unicode de pictogramas + seletor de variação.
EMOJI = re.compile('[\U0001F000-\U0001FAFF\U00002600-\U000027BF\U0001F900-\U0001F9FF'
                   '\U00002B00-\U00002BFF\U0000FE0F\U0000200D]')

erros: list[str] = []
avisos: list[str] = []


def falha(msg: str) -> None:
    erros.append(msg)
    print(f'::error::{msg}')


def aviso(msg: str) -> None:
    avisos.append(msg)
    print(f'::warning::{msg}')


def excluidas_do_jekyll() -> list[str]:
    """Prefixos que o `_config.yml` manda o Jekyll NÃO publicar (lidos do arquivo, não repetidos)."""
    cfg = RAIZ / '_config.yml'
    if not cfg.exists():
        return []
    dentro, itens = False, []
    for linha in cfg.read_text(encoding='utf-8').splitlines():
        if re.match(r'^exclude:\s*$', linha):
            dentro = True
            continue
        if dentro:
            m = re.match(r'^\s*-\s*"?([^"#]+?)"?\s*(#.*)?$', linha)
            if m:
                itens.append(m.group(1).strip().rstrip('/'))
            elif linha.strip() and not linha.lstrip().startswith('#') \
                    and not linha.startswith((' ', '\t', '-')):
                break
    return itens


def paginas() -> list[Path]:
    """Os `.html` do repo: rastreados + ainda não commitados (o esqueleto nasce sem commit)."""
    saida = subprocess.run(['git', 'ls-files', '--cached', '--others', '--exclude-standard', '*.html'],
                           cwd=RAIZ, capture_output=True, text=True, check=True).stdout
    fora = excluidas_do_jekyll()
    return [RAIZ / p for p in sorted(set(saida.split()))
            if p and not any(p == x or p.startswith(x + '/') for x in fora)]


def texto_visivel(bruto: str) -> str:
    s = re.sub(r'<script.*?</script>|<style.*?</style>|<!--.*?-->', ' ', bruto, flags=re.S)
    s = re.sub(r'<head>.*?</head>', lambda m: ' ' + ' '.join(re.findall(r'<title>(.*?)</title>', m.group(0), re.S)) + ' ',
               s, flags=re.S)
    s = re.sub(r'<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', H.unescape(s))


def lastmod(caminho: Path) -> str:
    """Data do último commit que tocou o arquivo (não mtime: no runner é a data do checkout).
    Arquivo ainda não commitado = está mudando agora → hoje."""
    r = subprocess.run(['git', 'log', '-1', '--format=%cs', '--', str(caminho.relative_to(RAIZ))],
                       cwd=RAIZ, capture_output=True, text=True)
    return r.stdout.strip() or dt.date.today().isoformat()


def rotulo(arq: Path) -> str:
    try:
        return str(arq.relative_to(RAIZ))
    except ValueError:
        return arq.name


def blocos_jsonld(arq: Path, bruto: str) -> list[dict]:
    saida: list[dict] = []
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', bruto, re.S):
        try:
            dados = json.loads(m.group(1))
        except json.JSONDecodeError as e:
            falha(f'{rotulo(arq)}: JSON-LD inválido ({e})')
            continue
        for proibido in ('aggregateRating', '"review"', 'interactionStatistic'):
            if proibido in m.group(1):
                falha(f'{rotulo(arq)}: {proibido} em dado estruturado — prova social fabricada')
        nos = dados.get('@graph', [dados]) if isinstance(dados, dict) else dados
        saida.extend(n for n in nos if isinstance(n, dict))
    return saida


def confere_faq(arq: Path, nos: list[dict], visivel: str) -> None:
    for no in nos:
        if no.get('@type') != 'FAQPage':
            continue
        for q in no.get('mainEntity', []):
            for rot, txt in (('pergunta', q.get('name', '')),
                             ('resposta', q.get('acceptedAnswer', {}).get('text', ''))):
                if re.sub(r'\s+', ' ', txt).strip() not in visivel:
                    falha(f'{rotulo(arq)}: {rot} do FAQPage não existe no texto visível: "{txt[:60]}…"')


def confere_assets(arq: Path, bruto: str) -> None:
    """Todo ARQUIVO local referenciado (src/href com extensão: assets/marcas/*, s/img/* — logo,
    favicon e og) existe em disco. Aceita relativo e absoluto: a home usa RELATIVO para funcionar
    também no endereço github.io, sem CNAME; a 404 usa absoluto."""
    vistos = set()
    local = re.compile(r'^/?(?!/)[\w./-]+\.(svg|png|jpe?g|webp|avif|gif|mp4|webm|ico|css|js|pdf|txt|json)$', re.I)
    for m in re.finditer(r'(?:src|href)="([^"?#]+)"', bruto):
        if local.match(m.group(1)):
            vistos.add(m.group(1).lstrip('/'))
    for m in re.finditer(r'srcset="([^"]+)"', bruto):
        for parte in m.group(1).split(','):
            cand = parte.strip().split(' ')[0]
            if local.match(cand):
                vistos.add(cand.lstrip('/'))
    # og:image e o logo do JSON-LD são URL absoluta do domínio: confere o arquivo por trás.
    for m in re.finditer(r'(?:content="|"logo": ")' + re.escape(BASE) + r'([^"]+)"', bruto):
        vistos.add(m.group(1))
    for ref in sorted(vistos):
        if (RAIZ / ref).is_file() or (ref.endswith('/') and (RAIZ / ref / 'index.html').is_file()):
            continue  # URL de pasta (og:url de /privacidade/) vale se a pasta tem index.html
        if ref in PENDENTES_DO_DESIGNER:
            aviso(f'{rotulo(arq)}: {ref} ainda não existe (pendente do designer)')
        else:
            falha(f'{rotulo(arq)}: referencia {ref}, que NÃO existe em disco')


def confere_copy(arq: Path, visivel: str) -> None:
    for nome, padrao in PROIBIDAS:
        for m in re.finditer(padrao, visivel, re.I):
            if NEGADORES.search(visivel[max(0, m.start() - 80):m.start()]):
                continue
            trecho = visivel[max(0, m.start() - 50):m.end() + 50].strip()
            falha(f'{rotulo(arq)}: copy proibida ({nome}): "…{trecho}…"')
            break
    if '!' in visivel:
        i = visivel.index('!')
        falha(f'{rotulo(arq)}: ponto de exclamação no texto visível: "…{visivel[max(0, i - 50):i + 10]}…"')
    m = EMOJI.search(visivel)
    if m:
        falha(f'{rotulo(arq)}: emoji no texto visível: "…{visivel[max(0, m.start() - 40):m.end() + 10]}…"')
    m = GRAFIA_ERRADA.search(visivel)
    if m:
        falha(f'{rotulo(arq)}: grafia de marca errada "{m.group(0)}" (essas marcas são minúsculas)')


def confere_titulo(arq: Path, bruto: str, titulos: dict[str, str]) -> None:
    m = re.search(r'<title>(.*?)</title>', bruto, re.S)
    if not m:
        falha(f'{rotulo(arq)}: página indexável sem <title>')
        return
    titulo = ' '.join(m.group(1).split())
    if titulo in titulos:
        falha(f'{rotulo(arq)}: <title> idêntico ao de {titulos[titulo]}')
    titulos[titulo] = rotulo(arq)
    if len(titulo) > 60:
        falha(f'{rotulo(arq)}: <title> com {len(titulo)} caracteres (máximo 60)')


def confere_descricao(arq: Path, bruto: str) -> None:
    m = re.search(r'name="description"\s+content="([^"]*)"', bruto)
    if not m:
        falha(f'{rotulo(arq)}: página indexável sem meta description')
        return
    n = len(H.unescape(m.group(1)).strip())
    if n > 155:
        falha(f'{rotulo(arq)}: meta description com {n} caracteres (máximo 155)')
    elif n < 70:
        aviso(f'{rotulo(arq)}: meta description com só {n} caracteres — cabe mais argumento')


def confere_og(arq: Path, bruto: str, canonical: str) -> None:
    og = dict(re.findall(r'property="(og:[a-z:_]+)"\s+content="([^"]*)"', bruto))
    for chave in ('og:type', 'og:title', 'og:description', 'og:url', 'og:image', 'og:site_name'):
        if not og.get(chave):
            falha(f'{rotulo(arq)}: sem {chave}')
    if og.get('og:url') and og['og:url'] != canonical:
        falha(f'{rotulo(arq)}: og:url ({og["og:url"]}) diferente do canonical ({canonical})')
    if og.get('og:image') and not og['og:image'].startswith('https://'):
        falha(f'{rotulo(arq)}: og:image tem que ser URL absoluta https')


def confere_home(arq: Path, nos: list[dict], bruto: str) -> None:
    """A home declara QUEM é (Organization) e O QUE vende (ItemList com todos os produtos).

    O assistente de IA cita o produto pelo NOME (ROADMAP_multi_produto.md §7.6/§8.6) — numa
    vitrine multiproduto, o ItemList é o que lhe dá os 9 nomes e para onde cada um leva.
    """
    canon = (RAIZ / '.whatsapp').read_text(encoding='utf-8').strip() if (RAIZ / '.whatsapp').exists() else ''
    orgs = [n for n in nos if n.get('@type') == 'Organization']
    if len(orgs) != 1:
        falha(f'{rotulo(arq)}: precisa de exatamente 1 Organization no JSON-LD (tem {len(orgs)})')
    else:
        o = orgs[0]
        if o.get('name') != 'corpfy':
            falha(f'{rotulo(arq)}: Organization.name deve ser "corpfy" (minúsculo), veio {o.get("name")!r}')
        if o.get('url') != BASE:
            falha(f'{rotulo(arq)}: Organization.url deve ser {BASE}')
        if not str(o.get('logo', '')).startswith(BASE):
            falha(f'{rotulo(arq)}: Organization.logo ausente ou fora de {BASE}')
        tel = (o.get('contactPoint') or {}).get('telephone')
        if canon and tel != f'+{canon}':
            falha(f'{rotulo(arq)}: contactPoint.telephone {tel!r} não bate com +{canon} (.whatsapp)')

    listas = [n for n in nos if n.get('@type') == 'ItemList']
    if len(listas) != 1:
        falha(f'{rotulo(arq)}: precisa de exatamente 1 ItemList no JSON-LD (tem {len(listas)})')
        return
    itens = listas[0].get('itemListElement') or []
    paginas_prod = set(re.findall(r'<article class="prod[^"]*" id="p-([\w-]+)"', bruto))
    if not paginas_prod:
        falha(f'{rotulo(arq)}: nenhuma página de produto (<article class="prod" id="p-<slug>">) no HTML')
    elif len(itens) != len(paginas_prod):
        falha(f'{rotulo(arq)}: ItemList com {len(itens)} itens, mas a página tem {len(paginas_prod)} produtos')
    if listas[0].get('numberOfItems') != len(itens):
        falha(f'{rotulo(arq)}: numberOfItems ({listas[0].get("numberOfItems")}) diferente dos {len(itens)} itens do ItemList')
    posicoes = []
    for li in itens:
        if li.get('@type') != 'ListItem':
            falha(f'{rotulo(arq)}: elemento do ItemList não é ListItem: {li.get("@type")!r}')
            continue
        posicoes.append(li.get('position'))
        it = li.get('item') or {}
        nome = it.get('name')
        if it.get('@type') not in TIPOS_PRODUTO:
            falha(f'{rotulo(arq)}: item {nome!r} com @type {it.get("@type")!r} (use {sorted(TIPOS_PRODUTO)})')
        if not nome:
            falha(f'{rotulo(arq)}: item do ItemList sem name')
        if not str(it.get('url', '')).startswith('https://'):
            falha(f'{rotulo(arq)}: item {nome!r} sem url https')
    if sorted(p for p in posicoes if isinstance(p, int)) != list(range(1, len(itens) + 1)):
        falha(f'{rotulo(arq)}: positions do ItemList não são 1..{len(itens)}: {posicoes}')


def confere_arquivos_de_raiz() -> None:
    robots = RAIZ / 'robots.txt'
    if not robots.exists():
        falha('robots.txt não existe')
    elif 'Sitemap:' not in robots.read_text(encoding='utf-8'):
        falha('robots.txt sem linha `Sitemap:`')
    llms = RAIZ / 'llms.txt'
    if not llms.exists():
        falha('llms.txt não existe — é o que diz ao assistente o que cada sistema é e o que NÃO é')
    else:
        txt = llms.read_text(encoding='utf-8')
        if '!' in txt or EMOJI.search(txt):
            falha('llms.txt com "!" ou emoji — mesma regra de copy da página')
    if not (RAIZ / '7b3e9c1a4f6d24b8e0a5c7d9f1234567.txt').exists():
        falha('chave do IndexNow (7b3e9c1a4f6d24b8e0a5c7d9f1234567.txt) sumiu da raiz')


def confere_http(urls: list[str]) -> None:
    """Cada <loc> responde 200 sem redirect. URL NOVA (fora do sitemap anterior) é só aviso —
    e enquanto o domínio não estiver ligado, TUDO é aviso (www.corpfy.com ainda não serve)."""
    import urllib.error
    import urllib.request

    ja_existiam: set[str] = set()
    for ref in (os.environ.get('GITHUB_EVENT_BEFORE') or '', 'HEAD~1', 'HEAD'):
        if not ref or set(ref) == {'0'}:
            continue
        anterior = subprocess.run(['git', 'show', f'{ref}:sitemap.xml'], cwd=RAIZ,
                                  capture_output=True, text=True)
        if anterior.returncode == 0:
            ja_existiam = set(re.findall(r'<loc>([^<]+)</loc>', anterior.stdout))
            break
    dominio_ligado = (RAIZ / 'CNAME').exists()

    class SemRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *a, **k):
            return None

    opener = urllib.request.build_opener(SemRedirect)
    for u in urls:
        req = urllib.request.Request(u, method='HEAD', headers={'User-Agent': 'seo.py/1.0 (CI)'})
        try:
            with opener.open(req, timeout=20) as r:
                if r.status != 200:
                    raise urllib.error.HTTPError(u, r.status, 'status', r.headers, None)
        except Exception as e:
            codigo = getattr(e, 'code', type(e).__name__)
            if dominio_ligado and u in ja_existiam:
                falha(f'<loc> {u} respondeu {codigo} — sitemap não pode listar redirect nem erro')
            else:
                aviso(f'<loc> {u} respondeu {codigo} (URL nova ou domínio ainda não ligado)')


def confere_idioma(arq: Path, bruto: str, visivel: str) -> None:
    lang = (re.search(r'<html lang="([^"]+)"', bruto) or [None, ''])[1]
    pasta = arq.relative_to(RAIZ).parts[0]
    if lang[:2] != (pasta if pasta in ('en', 'es') else 'pt'):
        falha(f'{rotulo(arq)}: <html lang="{lang}"> não bate com a pasta')
    if lang[:2] in ('en', 'es'):
        rotulos = ' '.join(re.findall(r'(?:aria-label|alt|title|content)="([^"]*)"', bruto))
        rotulos += ' ' + ' '.join(re.findall(r'content:"([^"]*)"', bruto))  # texto posto pelo CSS
        limpo = PODE_PT.sub(' ', visivel + ' ' + H.unescape(rotulos))
        achados = {m.group(0) for m in SO_PT.finditer(limpo)}
        if achados:
            falha(f'{rotulo(arq)}: texto em português numa página "{lang}": {sorted(achados)[:8]}')


def confere_hreflang(alts: dict[str, dict[str, str]]) -> None:
    """Cada página lista as três línguas e a si mesma, e as outras apontam de volta (senão o Google ignora)."""
    for url, a in alts.items():
        if set(a) != {'pt-BR', 'en', 'es', 'x-default'}:
            falha(f'{url}: hreflang incompleto: {sorted(a)}')
        elif url not in a.values():
            falha(f'{url}: hreflang não inclui a própria página')
        for outra in set(a.values()):
            if alts.get(outra) != a:
                falha(f'{url}: hreflang não é recíproco com {outra}')


ALTS: dict[str, dict[str, str]] = {}


def gravar(urls: list[tuple[str, str]]) -> None:
    linhas = ['<?xml version="1.0" encoding="UTF-8"?>',
              '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for loc, mod in sorted(urls):
        linhas += ['  <url>', f'    <loc>{loc}</loc>', f'    <lastmod>{mod}</lastmod>']
        linhas += [f'    <xhtml:link rel="alternate" hreflang="{h}" href="{u}"/>' for h, u in ALTS.get(loc, {}).items()]
        linhas.append('  </url>')
    linhas.append('</urlset>')
    (RAIZ / 'sitemap.xml').write_text('\n'.join(linhas) + '\n', encoding='utf-8')


def main() -> int:
    if '--copy' in sys.argv:
        for arq in paginas():
            confere_copy(arq, texto_visivel(arq.read_text(encoding='utf-8')))
        print(f'copy: {len(erros)} erro(s)')
        return 1 if erros else 0

    so_confere = '--check' in sys.argv
    urls: list[tuple[str, str]] = []
    titulos: dict[str, str] = {}
    confere_arquivos_de_raiz()

    for arq in paginas():
        bruto = arq.read_text(encoding='utf-8')
        visivel = texto_visivel(bruto)
        nos = blocos_jsonld(arq, bruto)
        confere_copy(arq, visivel)
        confere_faq(arq, nos, visivel)
        confere_assets(arq, bruto)

        if re.search(r'name="robots"[^>]*content="[^"]*noindex', bruto):
            continue  # 404 e afins ficam fora do sitemap

        n_h1 = len(re.findall(r'<h1[\s>]', bruto))
        if n_h1 != 1:
            falha(f'{rotulo(arq)}: {n_h1} <h1> (tem que ser exatamente 1)')
        mc = re.search(r'rel="canonical"\s+href="([^"]+)"', bruto)
        if not mc:
            falha(f'{rotulo(arq)}: página indexável sem canonical')
            continue
        canonical = mc.group(1)
        if not canonical.startswith(BASE):
            falha(f'{rotulo(arq)}: canonical {canonical} fora de {BASE}')
        confere_titulo(arq, bruto, titulos)
        confere_descricao(arq, bruto)
        confere_og(arq, bruto, canonical)
        confere_idioma(arq, bruto, visivel)
        ALTS[canonical] = dict(re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"', bruto))
        if canonical in HOMES:
            confere_home(arq, nos, bruto)
        urls.append((canonical, lastmod(arq)))

    if BASE not in {u for u, _ in urls}:
        falha(f'nenhuma página declara o canonical da home ({BASE})')
    if len(urls) != len({u for u, _ in urls}):
        falha('duas páginas declaram o MESMO canonical')

    confere_hreflang(ALTS)
    if not so_confere and not erros:
        gravar(urls)
    if '--http' in sys.argv and not erros:
        confere_http([u for u, _ in urls])

    print(f'{len(urls)} URL(s), {len(erros)} erro(s), {len(avisos)} aviso(s)')
    return 1 if erros else 0


if __name__ == '__main__':
    sys.exit(main())
