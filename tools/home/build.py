#!/usr/bin/env python3
"""Gera o index.html da home (Vitrine viva + fecho do Manifesto). Rode: python3 tools/home/build.py"""
import json, re, urllib.parse, pathlib, html

SITE = pathlib.Path(__file__).resolve().parents[2]
OUT = SITE / 'index.html'
SRC = pathlib.Path(__file__).parent

WA = 'https://wa.me/556293043053?text='
WA_GERAL = WA + 'Ol%C3%A1%2C%20vim%20pelo%20corpfy%20e%20quero%20ajuda%20para%20escolher%20um%20sistema.'
WA_PROB = WA + 'Ol%C3%A1%2C%20vim%20pelo%20corpfy%20e%20tenho%20um%20problema%20de%20neg%C3%B3cio%20que%20nenhum%20sistema%20resolve.'

def wa_prod(nome):
    return WA + 'Ol%C3%A1%2C%20quero%20conhecer%20o%20' + urllib.parse.quote(nome) + '%20%28vim%20pelo%20corpfy%29.'

# ---------------------------------------------------------------- telas (mini interfaces, dados fictícios)
def ab(t, s=''):
    return f'<div class="ab"><b>{t}</b>{f"<small>{s}</small>" if s else ""}</div>'

# ---- designer1: beleza (Fada), reservarhospedagem, vendeaqui
# Quadro inteiro opaco que troca de uma vez (visibility), e só o conteúdo NOVO entra com fade:
# dois quadros nunca ficam legíveis ao mesmo tempo. Classe .t-d1 = CSS do bloco designer1.
def d1_q(slug, cab, corpo, extra=''):
    return f'<div class="q t-d1 t-{slug}">{cab}{corpo}{extra}</div>'

def d1_cab(t, s='', av=''):
    a = f'<span class="d1-av">{av}</span>' if av else ''
    return f'<div class="d1-ab">{a}<span class="d1-ab__t"><b>{t}</b>{f"<small>{s}</small>" if s else ""}</span></div>'

def d1_nv(s):
    return f' d1-nv" style="--s:{s}s'

def d1_msg(txt, h, eu=False, nv=None, extra=''):
    c = 'd1-bl' + (' d1-bl--eu' if eu else '') + (d1_nv(nv) if nv is not None else '')
    ck = '<i class="d1-ck"></i>' if eu else ''
    return f'<p class="{c}">{txt}{extra}<small>{h}{ck}</small></p>'

def d1_card(t, sub, tag, ok=False):
    return (f'<span class="d1-card"><span><b>{t}</b><em>{sub}</em></span>'
            f'<span class="d1-tag{" d1-tag--ok" if ok else ""}">{tag}</span></span>')

D1_FADA = d1_cab('Fada', 'robô do salão', 'F')
D1_DIA = '<span class="d1-dia">hoje</span>'
D1_INP = '<div class="d1-in"><span>Mensagem</span><i></i></div>'
D1_M = [
  lambda nv=None: d1_msg('Bom dia. Se alguém da equipe faltar, me avise aqui.', '07:58', nv=nv),
  lambda nv=None: d1_msg('A Profissional A falta amanhã.', '08:02', eu=True, nv=nv),
  lambda nv=None: d1_msg('Certo. Vou procurar quem cubra os horários dela.', '08:02', nv=nv,
                         extra=d1_card('Amanhã, 14h às 18h', 'Profissional A', 'a cobrir')),
  lambda nv=None: d1_msg('Perguntei para a equipe quem pode cobrir amanhã.', '08:03', nv=nv),
  lambda nv=None: d1_msg('A Profissional B aceitou das 14h às 18h.', '08:15', nv=nv),
  lambda nv=None: d1_msg('Pronto. Os horários de amanhã estão cobertos.', '08:15', nv=nv,
                         extra=d1_card('Amanhã, 14h às 18h', 'Profissional B', 'coberto', ok=True)),
  lambda nv=None: d1_msg('Obrigada, Fada.', '08:16', eu=True, nv=nv),
]
def d1_chat(velhas, novas):
    corpo = D1_DIA + ''.join(D1_M[i]() for i in velhas) + ''.join(D1_M[i](s) for i, s in novas)
    return d1_q('beleza', D1_FADA, f'<div class="d1-chat">{corpo}</div>', D1_INP)

def d1_cal():
    hj = ' class="hj"'
    dias = ''.join(f'<i style="grid-column:{d + 1}"{hj if d == 4 else ""}>{d}</i>' for d in range(1, 8))
    rs = [('01', [(1, 3, 'Hóspede A'), (5, 7, 'Hóspede B')]), ('02', [(2, 6, 'Hóspede C')]), ('03', [(1, 2, 'Hóspede D'), (4, 7, 'Hóspede E')])]
    out = ''
    for r, (u, bs) in enumerate(rs, start=2):
        out += f'<span class="d1-u" style="grid-row:{r}">{u}</span>'
        out += ''.join(f'<span class="d1-rs" style="grid-row:{r};grid-column:{a + 1}/{z + 2}">{n}</span>' for a, z, n in bs)
    return f'<div class="d1-cal d1-nv" style="--s:0s"><span class="d1-hoje" style="grid-column:5"></span>{dias}{out}</div>'

def d1_funil(cont, prop, venda):
    def card(n):
        hi, n = n.startswith('*'), n.lstrip('*')
        return f'<i class="d1-c{" d1-c--hi d1-nvx" if hi else ""}"><b>{n}</b><s></s></i>'
    def col(t, cs, v=False):
        return f'<div class="d1-col{" d1-col--v" if v else ""}"><h6>{t}<span>{len(cs)}</span></h6>{"".join(card(c) for c in cs)}</div>'
    return d1_q('vendeaqui', d1_cab('Funil de vendas', 'exemplo'),
                f'<div class="d1-kb">{col("Contato", cont)}{col("Proposta", prop)}{col("Venda", venda, True)}</div>')

# ---- designer3: baterponto, seevia, seucondominio -------------------------------------------
# Cada quadro é uma tela inteira e opaca (classe d3): a troca desliza o quadro novo POR CIMA do
# anterior, então nunca há dois textos legíveis ao mesmo tempo. Medida-base: 1em = 5% da largura
# da tela, o quadro tem 20em × 12,5em em qualquer tamanho.
def d3i(inner, cls=''):
    return (f'<svg class="d3i{(" " + cls) if cls else ""}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{inner}</svg>')

D3_OK = d3i('<path d="M5 12.5l4.5 4.5L19 7.5"/>')
D3_REL = d3i('<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5v5l3.2 2"/>')
D3_DOC = d3i('<path d="M7 3h10v18l-2.5-1.6L12 21l-2.5-1.6L7 21z"/><path d="M9.7 8h4.6M9.7 12h4.6"/>')
D3_PORTA = d3i('<path d="M6 21V4h12v17M3.5 21h17"/><path d="M14.5 12.5h.01"/>')
D3_CAL = d3i('<rect x="4" y="5" width="16" height="15" rx="2.5"/><path d="M4 10h16M9 3v4M15 3v4"/>')
D3_VOTO = d3i('<rect x="4" y="4" width="16" height="16" rx="3.5"/><path d="M8.5 12l2.5 2.5 4.5-5"/>')
D3_PESSOA = d3i('<circle cx="12" cy="8.5" r="3.6"/><path d="M5 20c1-4 3.8-6 7-6s6 2 7 6"/>')
D3_CAIXA = d3i('<path d="M4 8l8-4 8 4v8.5L12 20.5 4 16.5z"/><path d="M4 8l8 4 8-4M12 12v8.5"/>')
D3_CARRO = d3i('<path d="M5 16.5V12l2-4.5h10l2 4.5v4.5z"/><path d="M5 12h14M7.5 16.5v2M16.5 16.5v2"/>')
D3_PLAY = '<svg class="d3i" viewBox="0 0 24 24"><path d="M8 5.5v13l10.5-6.5z" fill="currentColor"/></svg>'

def d3_cena(tipo):
    """Imagem de câmera em SVG (sem id, porque a gaveta clona a tela)."""
    barras = ''.join(f'M{x} 35v44' for x in range(51, 112, 6))
    cenas = {
        'portao': '<rect width="160" height="100" fill="#9fb1c0"/><circle cx="22" cy="34" r="17" fill="#5e7259"/>'
                  '<rect x="20" y="44" width="4" height="36" fill="#4a4137"/><rect y="42" width="160" height="40" fill="#857f72"/>'
                  '<rect x="44" y="30" width="72" height="52" fill="#2b3035"/>'
                  f'<path d="{barras}" stroke="#58606a" stroke-width="2.6"/><rect x="124" y="38" width="7" height="9" rx="1" fill="#efe9cf"/>'
                  '<rect y="80" width="160" height="20" fill="#5f5c56"/><path d="M0 86h160" stroke="#6d6a63" stroke-width="1"/>',
        'garagem': '<rect width="160" height="100" fill="#3b3f43"/><path d="M0 100L34 56h92l34 44z" fill="#575c61"/>'
                   '<rect x="34" y="14" width="92" height="42" fill="#45494e"/><rect x="62" y="20" width="36" height="5" rx="2" fill="#d9dde0" opacity=".75"/>'
                   '<path d="M60 60l9-13h24l9 13z" fill="#2a2e33"/><path d="M65 59l6-9h8v9zM82 59v-9h8l6 9z" fill="#6f7a84"/>'
                   '<rect x="48" y="59" width="64" height="20" rx="5" fill="#1f2226"/><rect x="51" y="64" width="9" height="4" rx="1.5" fill="#d8d2b5"/>'
                   '<rect x="100" y="64" width="9" height="4" rx="1.5" fill="#d8d2b5"/><circle cx="62" cy="80" r="6" fill="#0e0f11"/><circle cx="98" cy="80" r="6" fill="#0e0f11"/>',
        'quintal': '<rect width="160" height="100" fill="#a9bccb"/><rect y="48" width="160" height="52" fill="#6d8a5f"/>'
                   '<path d="M0 46h160" stroke="#cfc4ad" stroke-width="3"/>'
                   + ''.join(f'<rect x="{x}" y="34" width="5" height="16" fill="#cfc4ad"/>' for x in range(4, 160, 14)) +
                   '<circle cx="118" cy="30" r="20" fill="#4f6a47"/><rect x="116" y="40" width="5" height="22" fill="#4a4137"/>'
                   '<rect x="20" y="64" width="34" height="14" rx="2" fill="#8a8f93"/><rect x="24" y="58" width="26" height="7" rx="2" fill="#a7adb2"/>',
        'rua': '<rect width="160" height="100" fill="#aab7c3"/><rect x="0" y="24" width="44" height="40" fill="#8c8478"/><path d="M-4 26l26-16 26 16z" fill="#6f665c"/>'
               '<rect x="118" y="28" width="44" height="36" fill="#9a958b"/><path d="M112 30l26-14 26 14z" fill="#776f64"/>'
               '<path d="M58 54h44l58 46H0z" fill="#666a6e"/><path d="M0 64h58L0 100zM102 64h58v36z" fill="#8f8c86"/>'
               '<path d="M80 58v5M80 69v8M80 84v14" stroke="#e3dcb8" stroke-width="2.4"/>',
    }
    return f'<svg class="d3cena" viewBox="0 0 160 100" preserveAspectRatio="xMidYMid slice">{cenas[tipo]}</svg>'

def d3_cam(tipo, nome, cls='', vivo=True):
    selo = '<span class="sv__vivo">ao vivo</span>' if vivo else ''
    return f'<span class="sv__cam {cls}">{d3_cena(tipo)}<span class="sv__nome">{nome}</span>{selo}</span>'

def d3_bp(corpo, cls=''):
    return (f'<div class="q d3 bp {cls}"><div class="bp__top"><span class="bp__av">A</span><b>Funcionário A</b>'
            f'<span class="bp__dia">hoje</span></div><div class="bp__c">{corpo}</div></div>')

def d3_sv(corpo, sub):
    return (f'<div class="q d3 sv"><div class="sv__top"><span class="sv__logo"></span><b>Seevia</b><span>{sub}</span></div>'
            f'<div class="sv__c">{corpo}</div></div>')

def d3_sc(ativo, titulo, chip, corpo):
    ics = ''.join(f'<span class="{"on" if k == ativo else ""}">{ic}</span>' for k, ic in enumerate([D3_DOC, D3_PORTA, D3_CAL, D3_VOTO]))
    return (f'<div class="q d3 sc"><div class="sc__menu"><span class="sc__logo"></span>{ics}</div><div class="sc__m">'
            f'<div class="sc__top"><b>{titulo}</b>{chip}</div><div class="sc__c">{corpo}</div></div></div>')

D3 = {
'baterponto': [
  d3_bp('<div class="bp__agora"><span class="bp__rot">agora</span><b class="bp__h">08:00</b><span class="bp__prox">Próxima batida: <b>Entrada</b></span></div>'
        f'<span class="bp__bt">{D3_REL}<b>Bater ponto</b></span>'),
  d3_bp(f'<div class="bp__feito"><span class="bp__ok">{D3_OK}</span><b>Ponto registrado</b><span>Entrada às 08:00:12</span></div>'
        '<div class="bp__comp"><span class="bp__rot">comprovante</span><p><span>NSR</span><b>000001</b></p>'
        '<p><span>Data</span><b>hoje</b></p><p><span>Hora</span><b>08:00:12</b></p></div>'),
  d3_bp('<div class="bp__dia2"><div class="bp__lin"><span class="bp__rot">batidas de hoje</span><span class="bp__cont">3 de 4</span></div><div class="bp__bats">'
        + ''.join(f'<p><span>{n}</span><b>{h}</b>{D3_OK}</p>' for n, h in [('Entrada', '08:00'), ('Almoço', '12:00'), ('Volta', '13:00')]) +
        '<p class="pend"><span>Saída</span><b>--:--</b></p></div><span class="bp__jor">Jornada de exemplo: 08:00 às 17:00</span></div>'),
],
'seevia': [
  d3_sv(d3_cam('portao', 'Portão', 'sv__cam--g') + d3_cam('garagem', 'Garagem') + d3_cam('quintal', 'Quintal'), 'Minha casa'),
  d3_sv(f'<span class="sv__play">{d3_cena("garagem")}<span class="sv__nome">Garagem · 14:32</span><span class="sv__mov">movimento</span>'
        f'<span class="sv__bot">{D3_PLAY}<i style="--f:38%"></i><small>00:12</small></span></span>'
        '<span class="sv__tl"><span class="sv__horas"><small>00h</small><small>06h</small><small>12h</small><small>18h</small></span>'
        '<span class="sv__trilho"><i style="--a:14;--z:19"></i><i style="--a:33;--z:38"></i><i class="on" style="--a:58;--z:64"></i><i style="--a:76;--z:79"></i></span></span>', 'Gravações'),
  d3_sv(f'<div class="sv__viz"><div class="sv__vizcam">{d3_cena("rua")}<span class="sv__nome">Rua</span></div><div class="sv__lst">'
        '<p><span class="sv__avt" style="--c:#4f7cf0">A</span><b>Vizinho A</b><em class="sim">aceitou</em></p>'
        '<p><span class="sv__avt" style="--c:#0e9f8a">B</span><b>Vizinho B</b><em class="sim">aceitou</em></p>'
        '<p><span class="sv__avt" style="--c:#c2410c">C</span><b>Vizinho C</b><em>convite enviado</em></p>'
        '</div></div>', 'Vendo junto'),
],
'seucondominio': [
  d3_sc(0, 'Cobranças', '<span class="sc__chip">dezembro</span>',
        '<div class="sc__tab">'
        + ''.join(f'<p><b>Unidade {u}</b><span>R$ 500,00</span><em class="{c}">{t}</em></p>' for u, c, t in
                  [('101', 'pg', 'Pago'), ('102', 'aberto', 'Em aberto'), ('201', 'pg', 'Pago')]) +
        f'</div><span class="sc__bt sc__bt--sec">{D3_DOC}Gerar boletos</span>'),
  d3_sc(1, 'Portaria', '<span class="sc__chip">Portão</span>',
        f'<div class="sc__vis"><span class="sc__avt">{D3_PESSOA}</span><div><b>Visitante na portaria</b><span>Para a Unidade 101</span></div>'
        '<span class="sc__bt">Liberar</span></div>'
        f'<p class="sc__ev">{D3_CAIXA}<b>Encomenda · Unidade 204</b><span>09:40</span></p>'
        f'<p class="sc__ev">{D3_CARRO}<b>Morador entrou · Garagem</b><span>10:05</span></p>'),
  d3_sc(3, 'Assembleia online', '<span class="sc__chip sc__chip--vivo">votação aberta</span>',
        '<span class="sc__item">Item 1 de 3</span><b class="sc__pauta">Pauta de exemplo</b><div class="sc__vt">'
        + ''.join(f'<span>{n}</span><i style="--f:{f}%"></i><b>{v}</b>' for n, f, v in [('Sim', 63, 12), ('Não', 26, 5), ('Abstenção', 11, 2)]) +
        '</div>'),
],
}
# ---- fim designer3 ---------------------------------------------------------------------------

# ---- Sistema da Escola (designer1, 17/12/2026). Fonte: os 3 quadros que o site www.sistemadaescola.com.br já mostra,
# escolhidos pela sessão Site escola (portão, chamada pela entrada, boletim com publicação). Nomes fictícios,
# sem foto de aluno, sem contagem de presentes, sem GPS, sem boleto (financeiro é roadmap).
def esc_q(cab, sub, corpo):
    return d1_q('sistemadaescola', d1_cab(cab, sub, 'E'), f'<div class="d1-cx">{corpo}</div>')
TELAS_ESCOLA = [
  esc_q('Portão', 'entrada de hoje',
        '<div class="d1-co d1-nv" style="--s:0s"><div class="d1-co__u"><b>Ana L.</b><em>7º A</em></div>'
        '<p class="d1-st d1-st--ok">Entrou 07:02 pela catraca</p>'
        '<p class="d1-st d1-st--ok d1-st--m">Família avisada no WhatsApp</p>'
        '<p class="d1-st">Aluno A · 7º A · 07:05</p></div>'),
  esc_q('Chamada', '7º A · 1ª aula',
        '<div class="d1-co d1-nv" style="--s:0s"><div class="d1-co__u"><b>Montada pela entrada</b><em>o professor confere</em></div>'
        '<p class="d1-st d1-st--ok">Ana L. · presente 07:02</p>'
        '<p class="d1-st d1-st--ok">Aluno A · atraso 07:21</p>'
        '<p class="d1-st">Aluno B · falta justificada</p></div>'),
  esc_q('Boletim', '7º A · 1º bimestre',
        '<div class="d1-ac d1-nv" style="--s:0s"><p class="d1-ac__u">Matemática · Ana L.</p>'
        '<p><span>Nota lançada</span><span>8,5</span></p><p><span>Situação</span><span>rascunho</span></p>'
        '<p class="d1-ac__t"><span>Secretaria publica</span><b>família vê</b></p><p class="d1-ac__n">dados de exemplo</p></div>'),
]

TELAS_D1 = {
'beleza': [
  d1_chat([0], [(1, .3), (2, 1.3)]),
  d1_chat([0, 1, 2], [(3, .3), (4, 1.5)]),
  d1_chat([1, 2, 3, 4], [(5, .3), (6, 1.6)]),
],
'reservarhospedagem': [
  d1_q('reservarhospedagem', d1_cab('Reservas', 'mês de exemplo'), f'<div class="d1-cx">{d1_cal()}</div>'),
  d1_q('reservarhospedagem', d1_cab('Checkout', 'hoje'),
       '<div class="d1-cx"><div class="d1-co d1-nv" style="--s:0s"><div class="d1-co__u"><b>Unidade 01</b><em>Hóspede A</em></div>'
       '<p class="d1-st d1-st--ok">Checkout às 11h</p><p class="d1-st d1-st--ok d1-st--m">Limpeza avisada</p>'
       '<p class="d1-st">Próxima entrada: Hóspede B</p></div></div>'),
  d1_q('reservarhospedagem', d1_cab('Acerto', 'proprietário'),
       '<div class="d1-cx"><div class="d1-ac d1-nv" style="--s:0s"><p class="d1-ac__u">Unidade 01 · mês de exemplo</p>'
       '<p><span>Reservas</span><span>R$ 1.000,00</span></p><p><span>Taxas</span><span>− R$ 200,00</span></p>'
       '<p class="d1-ac__t"><span>A repassar</span><b>R$ 800,00</b></p><p class="d1-ac__n">valores de exemplo</p></div></div>'),
],
'vendeaqui': [
  # o mesmo funil em 3 momentos: a Empresa A anda de Contato para Venda
  d1_funil(['*Empresa A', 'Empresa B', 'Empresa C'], ['Empresa D', 'Empresa E'], ['Empresa F']),
  d1_funil(['Empresa B', 'Empresa C'], ['*Empresa A', 'Empresa D', 'Empresa E'], ['Empresa F']),
  d1_funil(['Empresa B', 'Empresa C'], ['Empresa D', 'Empresa E'], ['*Empresa A', 'Empresa F']),
],
}

TELAS = {
'beleza': TELAS_D1['beleza'],
'sistemadaescola': TELAS_ESCOLA,
'reservarhospedagem': TELAS_D1['reservarhospedagem'],
'vendeaqui': TELAS_D1['vendeaqui'],
# designer2: corpflix, acompanhaobra, atendeaqui — cada quadro é uma tela inteira e opaca (.q.d2)
'corpflix': [
  # 1) a TV no ar: o aviso que o cliente mandou, no player da recepção
  '<div class="q d2 d2-tvq"><div class="d2-tvtopo"><span class="d2-aovivo">no ar</span><b>Tela 01</b><span>recepção</span></div>'
  '<div class="d2-tv"><div class="d2-slide"><div class="d2-slide__tx"><span class="d2-tag">Aviso</span>'
  '<b>Manutenção do elevador</b><span>quinta, das 9h às 12h</span></div><i class="d2-slide__ico" aria-hidden="true"><i></i><i></i></i></div>'
  '<div class="d2-prog"><i class="f"></i><i class="a"></i><i></i><i></i></div></div></div>',
  # 2) a programação da tela: o que você mandou entrou na fila
  '<div class="q d2 d2-cf">' + ab('Programação', 'Tela 01 · recepção') + '<div class="d2-cx">'
  '<p class="d2-pl"><i class="d2-th d2-th--1"></i><b>Boas-vindas<small>imagem · 10 s</small></b></p>'
  '<p class="d2-pl d2-pl--novo"><i class="d2-th d2-th--2"></i><b>Manutenção do elevador<small>imagem · 15 s</small></b><span class="d2-chip">publicado</span></p>'
  '<p class="d2-pl"><i class="d2-th d2-th--3"></i><b>Vídeo de exemplo<small>vídeo · 30 s</small></b></p>'
  '<span class="d2-rod">3 itens em sequência</span></div></div>',
  # 3) o acompanhamento: cada tela, ligada ou não
  '<div class="q d2 d2-cf">' + ab('Telas', 'acompanhamento') + '<div class="d2-cx d2-grade">'
  + ''.join(f'<p class="d2-tl"><i class="d2-th d2-th--{n}"></i><b>Tela 0{n}<small>{lugar}</small></b><span class="d2-on">ligada</span></p>'
            for n, lugar in [(1, 'recepção'), (2, 'elevador'), (3, 'hall'), (4, 'academia')]) +
  '</div></div>',
],
'acompanhaobra': [
  # 1) cronograma por semana, com o dia de hoje e o avanço de cada etapa
  '<div class="q d2 d2-ob">' + ab('Cronograma', 'obra de exemplo') + '<div class="d2-cx"><div class="d2-gt">'
  '<span class="d2-gt__c"></span>' + ''.join(f'<span class="d2-gt__s">S{n}</span>' for n in range(1, 9)) + '<span class="d2-gt__c"></span>'
  + ''.join(f'<span class="d2-gt__n">{nome}</span><span class="d2-gt__l"><i style="--a:{a};--z:{z};--f:{f}%"></i></span><span class="d2-gt__p">{f}%</span>'
            for nome, a, z, f in [('Fundação', 0, 2, 100), ('Estrutura', 1, 4, 70), ('Alvenaria', 3, 6, 40), ('Acabamento', 5, 7, 0), ('Entrega', 7, 8, 0)]) +
  '<em class="d2-hoje"><small>hoje</small></em></div>'
  '<div class="d2-geral"><span>Avanço geral</span><b>52%</b><i style="--f:52%"></i></div></div></div>',
  # 2) medição: quanto de cada etapa foi feito, quanto vale e em que pé está
  '<div class="q d2 d2-ob">' + ab('Medição 03', 'obra de exemplo') + '<div class="d2-cx">'
  '<div class="d2-kpi"><p><small>Medido</small><b>51%</b></p><p><small>Valor da medição</small><b>R$ 10.000,00</b></p><p><small>Situação</small><span class="d2-chip d2-chip--am">em análise</span></p></div>'
  '<div class="d2-md">' + ''.join(f'<span>{nome}</span><i style="--f:{f}%"></i><b>{f}%</b>'
                                  for nome, f in [('Alvenaria', 90), ('Elétrica', 60), ('Hidráulica', 45), ('Pintura', 10)]) +
  '</div></div></div>',
  # 3) do contrato ao termo: a linha da obra e o aditivo em andamento
  '<div class="q d2 d2-ob">' + ab('Do contrato ao termo') + '<div class="d2-cx">'
  '<ol class="d2-et"><li class="f">Contrato</li><li class="f">Cotação</li><li class="f">Medições</li><li class="a">Aditivo 01</li><li>Termo</li></ol>'
  '<div class="d2-adt"><p class="d2-adt__t"><b>Aditivo 01</b><span class="d2-chip d2-chip--am">aguardando assinatura</span></p>'
  '<p><small>Prazo</small><b>+ 15 dias</b></p><p><small>Valor</small><b>+ R$ 2.000,00</b></p><p><small>Motivo</small><b>troca de material</b></p><p><small>Assinaturas</small><b>1 de 2</b></p></div>'
  '</div></div>',
],
'atendeaqui': [
  # 1) caixa de entrada única: WhatsApp, site e Telegram na mesma lista
  '<div class="q d2 d2-at">' + ab('Caixa de entrada', 'todos os canais') + '<div class="d2-cx d2-cx--lista">'
  '<p class="d2-abas"><b>Todas</b><span>WhatsApp</span><span>Site</span><span>Telegram</span></p>'
  + ''.join(f'<p class="d2-cv"><i class="d2-av" style="--av:{av}">{ini}</i><b>Cliente {ini}<small><em class="d2-cn d2-cn--{cn}">{cnome}</em> · {msg}</small></b>'
            f'<span class="d2-cv__h">{h}{nl}</span></p>'
            for ini, av, cn, cnome, msg, h, nl in [
                ('A', '#7c5cff', 'wa', 'WhatsApp', 'Vocês abrem no sábado?', '09:12', '<i class="d2-nl">2</i>'),
                ('B', '#0f8a7e', 'site', 'Site', 'Quero um orçamento.', '09:05', '<i class="d2-nl">1</i>'),
                ('C', '#c2410c', 'tg', 'Telegram', 'Obrigado, deu certo.', '08:47', ''),
                ('D', '#2563eb', 'wa', 'WhatsApp', 'Pode me mandar o endereço?', '08:30', '')]) +
  '</div></div>',
  # 2) a conversa aberta, já com o atendente que assumiu
  '<div class="q d2 d2-at">' + ab('Cliente A', 'WhatsApp') + '<div class="d2-cx d2-chat">'
  '<p class="d2-sis d2-sis--dia">hoje</p><p class="d2-bl">Olá, queria tirar uma dúvida.</p><p class="d2-bl">Vocês abrem no sábado?</p>'
  '<p class="d2-sis">Atendente 2 assumiu a conversa</p>'
  '<p class="d2-bl d2-bl--eu">Abrimos, sim. Das 8h às 12h.</p>'
  '<p class="d2-cmp"><span>Escreva uma mensagem</span></p></div></div>',
  # 3) a equipe: quem está online e com quantas conversas
  '<div class="q d2 d2-at">' + ab('Equipe', 'agora') + '<div class="d2-cx">'
  '<div class="d2-kpi d2-kpi--at"><p><small>Abertas</small><b>5</b></p><p><small>Na fila</small><b>1</b></p><p><small>Online</small><b>2 de 3</b></p></div>'
  + ''.join(f'<p class="d2-ag{" d2-ag--off" if off else ""}"><i class="d2-av" style="--av:{av}">{n}</i><b>Atendente {n}<small>{st}</small></b>'
            f'<span class="d2-carga">{"".join("<i></i>" for _ in range(c))}</span><span class="d2-ag__n">{tx}</span></p>'
            for n, av, st, c, tx, off in [
                (1, '#7c5cff', 'online', 3, '3 conversas', False),
                (2, '#0f8a7e', 'online', 2, '2 conversas', False),
                (3, '#8e8e93', 'ausente', 0, '', True)]) +
  '</div></div>',
],
'baterponto': D3['baterponto'],
'seevia': D3['seevia'],
'seucondominio': D3['seucondominio'],
}

# ---------------------------------------------------------------- produtos (fonte: site atual do corpfy)
P = [
 dict(slug='beleza', nome='Fada', art='a', fonte='briefing 05/12/2026 — o Rodrigo renomeou o beleza para Fada (marca e robô são um só); descrição nova dada por ele; categoria, data, status e preço iguais ao cartão anterior', cor='#8A5A1C', site='https://fada.corpfy.com', logar='https://fada.corpfy.com/logar', host='fada.corpfy.com',
      st='novo', st_txt='Novo · primeiros clientes', cat='Robôs de WhatsApp', iso='2026-12-04', data='dez 2026', pub_txt='Salão e consultório',
      desc='Cobre a falta de profissional no salão pelo WhatsApp: oferece o turno de quem faltou à equipe e confirma a cobertura.',
      preco='Orçado depois do diagnóstico.',
      wa=WA + 'Ol%C3%A1%2C%20quero%20conhecer%20a%20Fada%20para%20o%20meu%20sal%C3%A3o%20ou%20consult%C3%B3rio%20%28vim%20pelo%20corpfy%29.'),
 dict(slug='sistemadaescola', nome='Sistema da Escola', fonte='sessão Site escola, 18/12/2026 — frase = meta description de www.sistemadaescola.com.br aprovada pelo Rodrigo; público do BRIEFING.md; sem selo de estágio, sem ano e sem preço (regra da marca)', cor='#011F42', site='https://www.sistemadaescola.com.br', logar='https://app.sistemadaescola.com.br/logar', host='app.sistemadaescola.com.br',
      st=None, st_txt=None, cat='Gestão escolar', iso=None, data=None, pub_txt='Colégios particulares: Educação Infantil, Fundamental e Médio',
      desc='Gestão escolar para colégios particulares: catraca com rosto ou digital, chamada pronta, boletim e aviso à família.',
      preco='Orçado no WhatsApp.',
      wa=WA + 'Ol%C3%A1%2C%20quero%20conhecer%20o%20Sistema%20da%20Escola%20%28vim%20pelo%20corpfy%29.'),
 dict(slug='reservarhospedagem', nome='reservarhospedagem', cor='#0F766E', site='https://www.reservarhospedagem.app', logar='https://hospedagem.corpfy.com/logar', host='hospedagem.corpfy.com',
      st='piloto', st_txt='Em piloto', cat='Hospedagem', iso='2026-10-01', data='out 2026', pub_txt='Temporada, pousada e hotel pequeno',
      desc='Reserva direta no seu site, limpeza avisada no checkout e acerto com o proprietário. 2 unidades grátis.',
      preco='As 2 primeiras unidades são grátis.'),
 dict(slug='vendeaqui', nome='vendeaqui', cor='#15803D', site='https://www.vendeaqui.app', logar='https://vendeaqui.corpfy.com/logar', host='vendeaqui.corpfy.com',
      st='no-ar', st_txt='No ar · conta aberta pela equipe', cat='CRM de vendas', iso='2026-09-13', data='set 2026', pub_txt='Empresa',
      desc='CRM em que o funil anda quando o time registra contato, proposta e venda. Grátis para 1 usuário.',
      preco='Grátis para 1 usuário.'),
 dict(slug='corpflix', nome='Corpflix', cor='#9100FF', site='https://www.corpflix.com.br', logar='https://tv.corpfy.com/logar', host='tv.corpfy.com',
      st='no-ar', st_txt='No ar · sob orçamento', cat='Mídia indoor', iso='2026-09-11', data='set 2026', pub_txt='Empresa e condomínio',
      desc='TV de mídia indoor: a equipe instala o player, publica o que você manda e acompanha a tela.',
      preco='Sob orçamento.'),
 dict(slug='acompanhaobra', nome='acompanhaobra', cor='#B45309', site='https://www.acompanhaobra.app', logar='https://acompanhaobra.corpfy.com/logar', host='acompanhaobra.corpfy.com',
      st='no-ar', st_txt='No ar', cat='Gestão de obra', iso='2026-08-20', data='ago 2026', pub_txt='Empresa e condomínio',
      desc='A obra do contrato ao termo de conclusão: cotação, cronograma, medição e aditivo. A primeira é grátis.',
      preco='A primeira obra é grátis.'),
 dict(slug='atendeaqui', nome='atendeaqui', cor='#D93B18', site='https://www.atendeaqui.app', logar='https://atendeaqui.corpfy.com/logar', host='atendeaqui.corpfy.com',
      st='no-ar', st_txt='No ar · app iOS e Android', cat='Atendimento', iso='2026-07-11', data='jul 2026', pub_txt='Empresa',
      desc='WhatsApp, chat do site e Telegram numa caixa só, com vários atendentes. Grátis com 1 atendente.',
      preco='Grátis com 1 atendente.'),
 dict(slug='baterponto', nome='baterponto', cor='#7C3AED', site='https://www.baterponto.app', logar='https://baterponto.corpfy.com/logar', host='baterponto.corpfy.com',
      st='no-ar', st_txt='No ar · app iOS e Android', cat='Ponto eletrônico', iso='2026-07-10', data='jul 2026', pub_txt='Empresa e condomínio',
      desc='Ponto no celular do funcionário, com o comprovante na tela no mesmo segundo. Grátis até 2 pessoas.',
      preco='Grátis até 2 pessoas.'),
 dict(slug='seevia', nome='Seevia', cor='#104FD4', site='https://seevia.com.br', logar='https://play.google.com/store/apps/details?id=br.com.seevia.seevia', host='app Android',
      st='no-ar', st_txt='App Android', cat='Vizinhança solidária', iso='2026-06-13', data='jun 2026', pub_txt='Casa e vizinhança',
      desc='As câmeras da sua casa no celular, ao vivo e gravadas, com os vizinhos que aceitarem ver junto.',
      preco=None, app=True),
 dict(slug='seucondominio', wa='https://wa.me/556231429759?text=Ol%C3%A1%2C%20quero%20conhecer%20o%20Seu%20Condom%C3%ADnio%20%28vim%20pelo%20corpfy%29.', nome='Seu Condomínio', cor='#00789f', site='https://www.seucondominio.com.br', logar='https://condominio.corpfy.com/logar', host='condominio.corpfy.com',
      st='no-ar', st_txt='No ar', cat='Condomínio e administradora', iso=None, data=None, pub_txt='Condomínio e administradora',
      desc='Sistema de condomínio e administradora: financeiro, portaria, app do morador e assembleia online.',
      preco=None),
]
SELO = {'novo': 'Novo', 'piloto': 'Em piloto', 'no-ar': 'No ar'}
e = html.escape

# ---------------------------------------------------------------- filtro "Para quem é"
# (chave, rótulo do chip, nome no status, slugs NA ORDEM em que aparecem; o 1º vira a janela grande).
# Filtrar ESCONDE quem não serve e reordena a grade: o produto feito para aquele público vem primeiro;
# os que servem a qualquer empresa (atendeaqui, baterponto) vêm depois. O "Para quem" da gaveta
# (pub_txt) não muda: o filtro é navegação, não ficha. A contagem do chip sai daqui, nunca à mão.
# A vista "Todos" segue a ordem de P (a Fada, o mais novo, é a janela grande; slug interno 'beleza').
FILTROS = [
 ('todos', 'Todos', '', [p['slug'] for p in P]),
 ('condominio', 'Condomínio', 'condomínio', ['seucondominio', 'seevia', 'acompanhaobra', 'corpflix', 'baterponto']),
 ('salao', 'Salão e consultório', 'salão e consultório', ['beleza', 'atendeaqui', 'baterponto']),
 ('escolas', 'Escolas', 'escolas', ['sistemadaescola', 'atendeaqui', 'baterponto']),
 ('hospedagem', 'Hospedagem', 'hospedagem', ['reservarhospedagem', 'atendeaqui', 'baterponto']),
 ('empresa', 'Qualquer empresa', 'qualquer empresa', ['atendeaqui', 'baterponto', 'vendeaqui', 'corpflix', 'acompanhaobra']),
]
_slugs = {p['slug'] for p in P}
for _k, _r, _n, _o in FILTROS:
    assert set(_o) <= _slugs and len(set(_o)) == len(_o), _k
for p in P:
    p['pub'] = ' '.join(k for k, _, _, o in FILTROS if k != 'todos' and p['slug'] in o)

def filtro():
    out = []
    for k, rot, nome, ordem in FILTROS:
        n = len(ordem)
        on = 'true' if k == 'todos' else 'false'
        lab = f'{rot}, {n} produto' + ('' if n == 1 else 's')
        out.append(f'<button type="button" class="chip" data-f="{k}" data-nome="{nome}" data-ordem="{" ".join(ordem)}" aria-pressed="{on}" aria-label="{lab}">'
                   f'{rot}<span class="chip__n" aria-hidden="true">{n}</span></button>')
    return '\n        '.join(out)

def janela(i, p):
    s = p['slug']
    wa = p.get('wa') or wa_prod(p['nome'])
    frames = ''.join(f.replace('class="q', f'style="--k:{k}" class="q', 1) for k, f in enumerate(TELAS[s]))
    data = f'<time datetime="{p["iso"]}">{p["data"]}</time>' if p['iso'] else ''
    leg_meta = p['cat'] + (f' · {data}' if data else '')
    entrar_rot = 'Baixar no Google Play' if p.get('app') else 'Entrar'
    entrar_sub = 'App Android' if p.get('app') else p['host']
    dl = [('Para quem', p['pub_txt']), ('Categoria', p['cat'])]
    if p['iso']:
        dl.append(('Lançado em', data))
    if p['st_txt']:
        dl.append(('Situação', p['st_txt']))
    if p['preco']:
        dl.append(('Para começar', p['preco']))
    dls = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in dl)
    grande = ' jan--g' if i == 0 else ''
    return f'''
<article class="jan{grande}" id="p-{s}" data-pub="{p['pub']}" data-st="{p['st'] or ''}" style="--m:{p['cor']};--d:{round(0.42*i - 7, 2)}s">
  <h3 class="jan__h"><button type="button" class="jan__abrir" data-p="{s}" aria-haspopup="dialog">
    <span class="jan__barra"><span class="jan__luzes" aria-hidden="true"></span><span class="mk mk-{s}" aria-hidden="true"></span><span class="jan__url">{p['host']}</span>{f'<span class="selo selo--{p["st"]}">{SELO[p["st"]]}</span>' if p['st'] else ''}</span>
    <span class="tela" aria-hidden="true"><span class="tela__in">{frames}</span><span class="tela__ilu">ilustração</span></span>
    <span class="jan__leg"><span class="jan__nome">{p['nome']}</span><span class="jan__meta">{leg_meta}</span><span class="jan__desc">{p['desc']}</span><span class="jan__ver" aria-hidden="true">Abrir a gaveta</span></span>
  </button></h3>
  <div class="info">
    <p class="info__nome"><span class="mk mk-{s}" aria-hidden="true"></span>{p['nome']}</p>
    <p class="info__desc">{p['desc']}</p> <!-- fonte: {p.get('fonte', 'site atual — cartão do ' + p['nome'] + ' (descrição, categoria, data, status e preço iguais ao cartão anterior)')} -->
    <dl class="info__dl">{dls}</dl>
    <div class="info__acoes">
      <a class="bt bt--pri" href="{p['site']}" target="_blank" rel="noopener" aria-label="Conhecer {p.get('art','o')} {e(p['nome'])} (abre em nova aba)">Conhecer {p.get('art','o')} {p['nome']}</a>
      <a class="bt bt--wa" href="{wa}" target="_blank" rel="noopener" aria-label="Perguntar no WhatsApp sobre {p.get('art','o')} {e(p['nome'])} (abre em nova aba)">{ICO_WA}Perguntar no WhatsApp</a>
      <a class="bt bt--sec" href="{p['logar']}" aria-label="{entrar_rot}, {e(p['nome'])}"><span>{entrar_rot}</span><small>{entrar_sub}</small></a>
    </div>
    <p class="info__nota">As telas da janela são ilustrações, com dados de exemplo.</p>
  </div>
</article>'''

def linha_trilha(p):
    entrar = 'Google Play' if p.get('app') else 'Entrar'
    data = f'<time datetime="{p["iso"]}">{p["data"]}</time>' if p['iso'] else '<span>desde o início</span>'
    if not p['iso']:
        data = ''
    return f'''<!-- fonte: site atual — {p['nome']}: status e data do cartão anterior --><li style="--m:{p['cor']}"><span class="mk mk-{p['slug']}" aria-hidden="true"></span>
  <div class="tr__txt"><a class="tr__nome" href="#p-{p['slug']}" data-p="{p['slug']}">{p['nome']}</a><span>{p['cat']}{(' · ' + data) if data else ''}</span></div>
  <span class="tr__links"><a href="{p['site']}" target="_blank" rel="noopener" aria-label="Conhecer {p.get('art','o')} {e(p['nome'])} (abre em nova aba)">Conhecer</a><a href="{p['logar']}" aria-label="{entrar}, {e(p['nome'])}">{entrar}</a></span></li>'''

ICO_WA = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 0 1-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 0 1-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 0 1 2.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0 0 12.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 0 0 5.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 0 0-3.48-8.413Z"/></svg>'

FAQ = [
 ('O corpfy investe em startups?', 'Não. O corpfy não investe dinheiro em empresas e não recebe projetos de fora. Ele cria os próprios produtos, todos sobre o mesmo motor. Se você tem um problema de negócio que nenhum sistema resolve, conte no WhatsApp: o próximo produto pode sair dele.'),
 ('Já sou cliente. Onde eu entro?', 'Cada produto tem a sua entrada, no endereço produto.corpfy.com/logar: condominio, baterponto, atendeaqui, acompanhaobra, tv, vendeaqui, hospedagem e fada. O Sistema da Escola entra por app.sistemadaescola.com.br, e o Seevia é um app para Android. No portfólio, cada cartão tem o botão Entrar.'),
 ('Quanto custa?', 'Cada produto tem o seu preço. Vários começam grátis: o baterponto até 2 pessoas, o atendeaqui com 1 atendente, o vendeaqui para 1 usuário, a primeira obra no acompanhaobra e as 2 primeiras unidades no reservarhospedagem. O Corpflix é sob orçamento, a Fada é orçada depois do diagnóstico, e o Sistema da Escola é orçado no WhatsApp.'),
 ('Os produtos são de empresas diferentes?', 'Não. Todos são da mesma empresa e rodam no mesmo motor. Cada um tem nome, site e preço próprios, e você contrata só o que usar.'),
 ('Uso mais de um produto. Tenho um login só?', 'Não. Cada produto tem a sua entrada, e não existe pacote com todos. Você entra em cada um pelo endereço dele.'),
 ('O que é o motor?', 'É o sistema próprio sobre o qual os dez produtos são construídos. A primeira linha dele foi escrita em 2012, e hoje ele roda sistemas usados todos os dias.'),
 ('Não sei qual produto serve para mim. E agora?', 'Chame no WhatsApp e conte o que acontece no seu negócio. A gente indica o produto certo, ou diz com franqueza que nenhum resolve ainda.'),
]
# o texto visível diz "cada janela tem o botão Entrar" (a página não tem cartões)
FAQ[1] = (FAQ[1][0], FAQ[1][1].replace('No portfólio, cada cartão tem o botão Entrar.', 'Na vitrine, a gaveta de cada produto tem o botão Entrar.'))

def jsonld():
    itens = []
    for n, p in enumerate(P, 1):
        d = ('Em piloto. ' if p['st'] == 'piloto' else '') + p['desc']
        itens.append({'@type': 'ListItem', 'position': n, 'item': {'@type': 'Service', 'name': p['nome'], 'url': p['site'], 'description': d}})
    g = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Organization', '@id': 'https://www.corpfy.com/#org', 'name': 'corpfy', 'url': 'https://www.corpfy.com/',
         'logo': 'https://www.corpfy.com/s/img/corpfy-logo.svg',
         'description': 'Casa de produtos de software: dez produtos, cada um para um problema, todos sobre o mesmo motor próprio.',
         'contactPoint': {'@type': 'ContactPoint', 'telephone': '+556293043053', 'contactType': 'sales', 'availableLanguage': 'pt-BR'}},
        {'@type': 'ItemList', '@id': 'https://www.corpfy.com/#portfolio', 'name': 'Portfólio do corpfy', 'numberOfItems': len(P), 'itemListElement': itens},
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]},
    ]}
    return json.dumps(g, ensure_ascii=False, separators=(',', ':'))

def marcas_css():
    out = []
    for p in P:
        svg = (SITE / 'assets/marcas' / f"{p['slug']}.svg").read_text()
        svg = re.sub(r'<title>.*?</title>', '', svg)
        svg = re.sub(r'\s+', ' ', svg).strip()
        svg = svg.replace('"', "'")
        enc = urllib.parse.quote(svg, safe=" '=:/,.-()#;")
        enc = enc.replace('#', '%23')
        out.append(f'.mk-{p["slug"]}{{background-image:url("data:image/svg+xml,{enc}")}}')
    return '\n'.join(out)

def logo():
    svg = (SITE / 's/img/corpfy-logo-negativo.svg').read_text().strip()
    return svg.replace('<svg ', '<svg class="logo" role="img" aria-label="corpfy" focusable="false" ', 1)

def sem_notas(t):
    """Tira do HTML publicado os comentários de HTML, CSS e JS (são notas internas; ficam só aqui no fonte)."""
    t = re.sub(r'(<(style|script)\b[^>]*>)(.*?)(</\2>)',
               lambda m: m[1] + (m[3] if 'json' in m[1] else re.sub(r'/\*.*?\*/', '', m[3], flags=re.S)) + m[4], t, flags=re.S)
    t = re.sub(r'<!--.*?-->', '', t, flags=re.S)
    t = re.sub(r'[ \t]+$', '', t, flags=re.M)
    t = re.sub(r'\n{3,}', '\n\n', t)
    assert '<!--' not in t and '/*' not in t, 'sobrou comentário no HTML publicado'
    return t

def main():
    t = (SRC / 'template.html').read_text()
    entrar = ''.join(
        f'<li><a href="{p["logar"]}" style="--m:{p["cor"]}"><span class="mk mk-{p["slug"]}" aria-hidden="true"></span><span class="em__n">{p["nome"]}</span><span class="em__s">{"Google Play" if p.get("app") else p["host"]}</span></a></li>'
        for p in ([q for q in P if q['slug'] == 'seucondominio'] + [q for q in P if q['slug'] != 'seucondominio']))
    rodape = ''.join(
        f'<li style="--m:{p["cor"]}"><a class="rp__n" href="{p["site"]}" target="_blank" rel="noopener">{p["nome"]}</a><a class="rp__e" href="{p["logar"]}" aria-label="{"App Android" if p.get("app") else "Entrar"}, {e(p["nome"])}">{"App Android" if p.get("app") else "Entrar"}</a></li>'
        for p in P)
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details> <!-- fonte: site atual — FAQ (mesmo texto) -->' for q, a in FAQ)
    tr = {k: ''.join(linha_trilha(p) for p in P if p['st'] == k) for k in SELO}
    rep = {
        '%%MARCAS%%': marcas_css(), '%%LOGO%%': logo(), '%%JSONLD%%': jsonld(),
        '%%JANELAS%%': ''.join(janela(i, p) for i, p in enumerate(P)), '%%FILTRO%%': filtro(),
        '%%ENTRAR%%': entrar, '%%RODAPE%%': rodape, '%%FAQ%%': faq,
        '%%TR_PILOTO%%': tr['piloto'], '%%TR_NOVO%%': tr['novo'], '%%TR_NOAR%%': tr['no-ar'],
        '%%WA_GERAL%%': WA_GERAL, '%%WA_PROB%%': WA_PROB, '%%ICO_WA%%': ICO_WA,
    }
    for k, v in rep.items():
        t = t.replace(k, v)
    assert '%%' not in t, re.findall(r'%%\w+%%', t)
    t = sem_notas(t)
    OUT.write_text(t)
    print(OUT, len(t.encode()), 'bytes')

main()
