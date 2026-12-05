#!/usr/bin/env python3
"""Gera o index.html da home (Vitrine viva + fecho do Manifesto). Rode: python3 tools/home/build.py"""
import json, re, urllib.parse, pathlib, html

SITE = pathlib.Path(__file__).resolve().parents[2]
OUT = SITE / 'index.html'
SRC = pathlib.Path(__file__).parent

WA = 'https://wa.me/5562985673142?text='
WA_GERAL = WA + 'Ol%C3%A1%2C%20vim%20pelo%20corpfy%20e%20quero%20ajuda%20para%20escolher%20um%20sistema.'
WA_PROB = WA + 'Ol%C3%A1%2C%20vim%20pelo%20corpfy%20e%20tenho%20um%20problema%20de%20neg%C3%B3cio%20que%20nenhum%20sistema%20resolve.'

def wa_prod(nome):
    return WA + 'Ol%C3%A1%2C%20quero%20conhecer%20o%20' + urllib.parse.quote(nome) + '%20%28vim%20pelo%20corpfy%29.'

# ---------------------------------------------------------------- telas (mini interfaces, dados fictícios)
def ab(t, s=''):
    return f'<div class="ab"><b>{t}</b>{f"<small>{s}</small>" if s else ""}</div>'

TELAS = {
'beleza': [
  '<div class="q q--chat">' + ab('Fada', 'robô do salão') + '<div class="cx"><span class="dia">hoje</span>'
  '<p class="bl bl--eu">A Profissional A falta amanhã.</p>'
  '<p class="bl">Certo. Vou procurar quem cubra os horários dela.</p></div></div>',
  '<div class="q q--chat">' + ab('Fada', 'robô do salão') + '<div class="cx"><span class="dia">hoje</span>'
  '<p class="bl">Perguntei para a equipe quem pode cobrir amanhã.</p>'
  '<p class="bl">A Profissional B aceitou das 14h às 18h.</p></div></div>',
  '<div class="q q--chat">' + ab('Fada', 'robô do salão') + '<div class="cx"><span class="dia">hoje</span>'
  '<p class="bl">Pronto. Os horários de amanhã estão cobertos.</p>'
  '<p class="bl bl--eu">Obrigada, Fada.</p></div></div>',
],
'reservarhospedagem': [
  '<div class="q">' + ab('Reservas', 'mês de exemplo') + '<div class="cx"><div class="cal">'
  + ''.join(f'<i style="grid-column:{d+1}">{d}</i>' for d in range(1, 11)) +
  '<span class="cal__u" style="--r:2">Unid. 01</span><span class="cal__b" style="--r:2;--a:2;--z:6">Hóspede A</span><span class="cal__b" style="--r:2;--a:7;--z:10">Hóspede B</span>'
  '<span class="cal__u" style="--r:3">Unid. 02</span><span class="cal__b" style="--r:3;--a:4;--z:9">Hóspede C</span>'
  '</div></div></div>',
  '<div class="q">' + ab('Checkout') + '<div class="cx cx--centro"><div class="cart"><b>Unidade 01</b><span class="mut">checkout às 11h</span>'
  '<span class="ok">Limpeza avisada</span><span class="ln" style="--w:80%"></span><span class="ln" style="--w:55%"></span></div></div></div>',
  '<div class="q">' + ab('Acerto com o proprietário') + '<div class="cx"><div class="tab">'
  '<span>Reservas</span><span>R$ 1.000,00</span><span>Taxas</span><span>R$ 200,00</span>'
  '<b>A repassar</b><b>R$ 800,00</b></div><span class="mut">valores de exemplo</span></div></div>',
],
'vendeaqui': [
  # o mesmo funil em 3 momentos: a Empresa A anda de Contato para Venda
  '<div class="q">' + ab('Funil de vendas') + '<div class="cx"><div class="kb">'
  '<div><h6>Contato</h6><i class="hi">Empresa A</i><i>Empresa B</i><i>Empresa C</i></div>'
  '<div><h6>Proposta</h6><i>Empresa D</i></div><div><h6>Venda</h6></div></div></div></div>',
  '<div class="q">' + ab('Funil de vendas') + '<div class="cx"><div class="kb">'
  '<div><h6>Contato</h6><i>Empresa B</i><i>Empresa C</i></div>'
  '<div><h6>Proposta</h6><i class="hi">Empresa A</i><i>Empresa D</i></div><div><h6>Venda</h6></div></div></div></div>',
  '<div class="q">' + ab('Funil de vendas') + '<div class="cx"><div class="kb">'
  '<div><h6>Contato</h6><i>Empresa B</i><i>Empresa C</i></div>'
  '<div><h6>Proposta</h6><i>Empresa D</i></div><div><h6>Venda</h6><i class="hi">Empresa A</i></div></div></div></div>',
],
'corpflix': [
  '<div class="q q--tv"><div class="tv tv--a"><small>recepção</small><b>Bem-vindo</b><span>mensagem de exemplo</span></div><div class="tv__barra"><i></i>Tela 01</div></div>',
  '<div class="q q--tv"><div class="tv tv--b"><small>aviso do dia</small><b>Texto de exemplo</b><span class="ln" style="--w:70%"></span><span class="ln" style="--w:45%"></span></div><div class="tv__barra"><i></i>Tela 01</div></div>',
  '<div class="q q--escuro">' + ab('Telas acompanhadas') + '<div class="cx"><div class="lst">'
  '<p><i class="on"></i>Tela 01 · recepção<span>no ar</span></p><p><i class="on"></i>Tela 02 · elevador<span>no ar</span></p><p><i class="on"></i>Tela 03 · hall<span>no ar</span></p>'
  '</div></div></div>',
],
'acompanhaobra': [
  '<div class="q">' + ab('Cronograma', 'obra de exemplo') + '<div class="cx"><div class="gt">'
  '<span>Fundação</span><i style="--a:0;--z:30;--f:100%"></i><span>Estrutura</span><i style="--a:22;--z:62;--f:70%"></i>'
  '<span>Acabamento</span><i style="--a:55;--z:88;--f:15%"></i><span>Entrega</span><i style="--a:88;--z:100;--f:0%"></i>'
  '<em style="--h:48"></em></div></div></div>',
  '<div class="q">' + ab('Medição 03', 'obra de exemplo') + '<div class="cx"><div class="md">'
  '<span>Alvenaria</span><i style="--f:90%"></i><span>Elétrica</span><i style="--f:60%"></i><span>Hidráulica</span><i style="--f:45%"></i><span>Pintura</span><i style="--f:10%"></i>'
  '</div></div></div>',
  '<div class="q">' + ab('Do contrato ao termo') + '<div class="cx"><ol class="et">'
  '<li class="f">Contrato</li><li class="f">Cotação</li><li class="f">Medições</li><li class="a">Aditivo 01</li><li>Termo de conclusão</li>'
  '</ol></div></div>',
],
'atendeaqui': [
  '<div class="q">' + ab('Caixa de entrada') + '<div class="cx"><div class="cv">'
  '<p><i class="c-wa">WhatsApp</i><b>Cliente A</b><span class="ln" style="--w:70%"></span></p>'
  '<p><i class="c-site">Site</i><b>Cliente B</b><span class="ln" style="--w:55%"></span></p>'
  '<p><i class="c-tg">Telegram</i><b>Cliente C</b><span class="ln" style="--w:62%"></span></p>'
  '</div></div></div>',
  '<div class="q q--chat q--chat-b">' + ab('Cliente A', 'WhatsApp · com Atendente 2') + '<div class="cx">'
  '<p class="bl">Olá, queria tirar uma dúvida.</p><p class="bl bl--eu">Claro. Pode mandar.</p></div></div>',
  '<div class="q">' + ab('Atendentes') + '<div class="cx"><div class="lst lst--claro">'
  '<p><i class="on"></i>Atendente 1<span>3 conversas</span></p><p><i class="on"></i>Atendente 2<span>2 conversas</span></p><p><i></i>Atendente 3<span>ausente</span></p>'
  '</div></div></div>',
],
'baterponto': [
  '<div class="q q--fone"><div class="fone"><small>bom dia</small><b class="fone__h">08:00</b><span class="fone__bt">Bater ponto</span></div></div>',
  '<div class="q q--fone"><div class="fone"><span class="ok">Entrada registrada</span><b class="fone__h">08:00</b><small>comprovante</small><b class="fone__nsr">NSR 000001</b></div></div>',
  '<div class="q q--fone"><div class="fone fone--lista"><small>hoje</small><p>Entrada<b>08:00</b></p><p>Saída<b>12:00</b></p><p>Volta<b>13:00</b></p></div></div>',
],
'seevia': [
  '<div class="q q--cam"><div class="cams"><i class="cm cm--1"><span>Câmera 1</span></i><i class="cm cm--2"><span>Câmera 2</span></i><i class="cm cm--3"><span>Câmera 3</span></i><i class="cm cm--4"><span>Câmera 4</span></i></div></div>',
  '<div class="q q--cam"><i class="cm cm--2 cm--g"><span>Câmera 2 · gravação</span></i><div class="tl"><i style="--a:8;--z:22"></i><i style="--a:40;--z:52"></i><i style="--a:70;--z:78"></i><em style="--h:46"></em></div></div>',
  '<div class="q q--escuro">' + ab('Vizinhos que veem junto') + '<div class="cx"><div class="lst">'
  '<p><i class="on"></i>Vizinho A<span>aceitou</span></p><p><i class="on"></i>Vizinho B<span>aceitou</span></p><p><i></i>Vizinho C<span>convite enviado</span></p>'
  '</div></div></div>',
],
'seucondominio': [
  '<div class="q">' + ab('Financeiro', 'condomínio de exemplo') + '<div class="cx"><div class="br">'
  + ''.join(f'<i style="--a:{a}%;--b:{b}%"></i>' for a, b in [(70,55),(62,58),(80,60),(74,66),(86,62),(78,57)]) +
  '</div><p class="lg"><i></i>receitas<i class="d"></i>despesas</p></div></div>',
  '<div class="q">' + ab('Portaria') + '<div class="cx"><div class="lst lst--claro">'
  '<p><i class="on"></i>Visitante liberado · Bloco A<span>09:12</span></p><p><i class="on"></i>Entrega recebida · Bloco B<span>09:40</span></p><p><i class="on"></i>Morador entrou · Bloco A<span>10:05</span></p>'
  '</div></div></div>',
  '<div class="q">' + ab('Assembleia online') + '<div class="cx"><b class="pa">Pauta de exemplo</b><div class="vt">'
  '<span>Sim</span><i style="--f:64%"></i><span>Não</span><i style="--f:26%"></i><span>Abstenção</span><i style="--f:10%"></i>'
  '</div><span class="mut">votação aberta</span></div></div>',
],
}

# ---------------------------------------------------------------- produtos (fonte: site atual do corpfy)
P = [
 dict(slug='beleza', nome='beleza', cor='#BE185D', site='https://beleza.corpfy.com', logar='https://beleza.corpfy.com/logar', host='beleza.corpfy.com',
      st='novo', st_txt='Novo · primeiros clientes', cat='Robôs de WhatsApp', iso='2026-12-04', data='dez 2026', pub='salao', pub_txt='Salão e consultório',
      desc='Robôs de WhatsApp sob medida para salão e consultório. O primeiro, a Fada, cobre falta de profissional.',
      preco='Orçado depois do diagnóstico.',
      wa=WA + 'Ol%C3%A1%2C%20quero%20conhecer%20o%20beleza%20para%20o%20meu%20sal%C3%A3o%20ou%20consult%C3%B3rio%20%28vim%20pelo%20corpfy%29.'),
 dict(slug='reservarhospedagem', nome='reservarhospedagem', cor='#0F766E', site='https://www.reservarhospedagem.app', logar='https://hospedagem.corpfy.com/logar', host='hospedagem.corpfy.com',
      st='piloto', st_txt='Em piloto', cat='Hospedagem', iso='2026-10-01', data='out 2026', pub='hospedagem', pub_txt='Temporada, pousada e hotel pequeno',
      desc='Reserva direta no seu site, limpeza avisada no checkout e acerto com o proprietário. 2 unidades grátis.',
      preco='As 2 primeiras unidades são grátis.'),
 dict(slug='vendeaqui', nome='vendeaqui', cor='#15803D', site='https://www.vendeaqui.app', logar='https://vendeaqui.corpfy.com/logar', host='vendeaqui.corpfy.com',
      st='no-ar', st_txt='No ar · conta aberta pela equipe', cat='CRM de vendas', iso='2026-09-13', data='set 2026', pub='empresa', pub_txt='Empresa',
      desc='CRM em que o funil anda quando o time registra contato, proposta e venda. Grátis para 1 usuário.',
      preco='Grátis para 1 usuário.'),
 dict(slug='corpflix', nome='Corpflix', cor='#9100FF', site='https://www.corpflix.com.br', logar='https://tv.corpfy.com/logar', host='tv.corpfy.com',
      st='no-ar', st_txt='No ar · sob orçamento', cat='Mídia indoor', iso='2026-09-11', data='set 2026', pub='empresa condominio', pub_txt='Empresa e condomínio',
      desc='TV de mídia indoor: a equipe instala o player, publica o que você manda e acompanha a tela.',
      preco='Sob orçamento.'),
 dict(slug='acompanhaobra', nome='acompanhaobra', cor='#B45309', site='https://www.acompanhaobra.app', logar='https://acompanhaobra.corpfy.com/logar', host='acompanhaobra.corpfy.com',
      st='no-ar', st_txt='No ar', cat='Gestão de obra', iso='2026-08-20', data='ago 2026', pub='empresa condominio', pub_txt='Empresa e condomínio',
      desc='A obra do contrato ao termo de conclusão: cotação, cronograma, medição e aditivo. A primeira é grátis.',
      preco='A primeira obra é grátis.'),
 dict(slug='atendeaqui', nome='atendeaqui', cor='#D93B18', site='https://www.atendeaqui.app', logar='https://atendeaqui.corpfy.com/logar', host='atendeaqui.corpfy.com',
      st='no-ar', st_txt='No ar · app iOS e Android', cat='Atendimento', iso='2026-07-11', data='jul 2026', pub='empresa', pub_txt='Empresa',
      desc='WhatsApp, chat do site e Telegram numa caixa só, com vários atendentes. Grátis com 1 atendente.',
      preco='Grátis com 1 atendente.'),
 dict(slug='baterponto', nome='baterponto', cor='#7C3AED', site='https://www.baterponto.app', logar='https://baterponto.corpfy.com/logar', host='baterponto.corpfy.com',
      st='no-ar', st_txt='No ar · app iOS e Android', cat='Ponto eletrônico', iso='2026-07-10', data='jul 2026', pub='empresa condominio', pub_txt='Empresa e condomínio',
      desc='Ponto no celular do funcionário, com o comprovante na tela no mesmo segundo. Grátis até 2 pessoas.',
      preco='Grátis até 2 pessoas.'),
 dict(slug='seevia', nome='Seevia', cor='#104FD4', site='https://seevia.com.br', logar='https://play.google.com/store/apps/details?id=br.com.seevia.seevia', host='app Android',
      st='no-ar', st_txt='App Android', cat='Vizinhança solidária', iso='2026-06-13', data='jun 2026', pub='condominio', pub_txt='Casa e vizinhança',
      desc='As câmeras da sua casa no celular, ao vivo e gravadas, com os vizinhos que aceitarem ver junto.',
      preco=None, app=True),
 dict(slug='seucondominio', nome='Seu Condomínio', cor='#00789f', site='https://www.seucondominio.com.br', logar='https://condominio.corpfy.com/logar', host='condominio.corpfy.com',
      st='no-ar', st_txt='No ar', cat='Condomínio e administradora', iso=None, data=None, pub='condominio', pub_txt='Condomínio e administradora',
      desc='Sistema de condomínio e administradora: financeiro, portaria, app do morador e assembleia online.',
      preco=None),
]
SELO = {'novo': 'Novo', 'piloto': 'Em piloto', 'no-ar': 'No ar'}
e = html.escape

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
    dl.append(('Situação', p['st_txt']))
    if p['preco']:
        dl.append(('Para começar', p['preco']))
    dls = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in dl)
    grande = ' jan--g' if i == 0 else ''
    return f'''
<article class="jan{grande}" id="p-{s}" data-pub="{p['pub']}" data-st="{p['st']}" style="--m:{p['cor']};--d:{round(0.42*i - 7, 2)}s">
  <h3 class="jan__h"><button type="button" class="jan__abrir" data-p="{s}" aria-haspopup="dialog">
    <span class="jan__barra"><span class="jan__luzes" aria-hidden="true"></span><span class="mk mk-{s}" aria-hidden="true"></span><span class="jan__url">{p['host']}</span><span class="selo selo--{p['st']}">{SELO[p['st']]}</span></span>
    <span class="tela" aria-hidden="true"><span class="tela__in">{frames}</span><span class="tela__ilu">ilustração</span></span>
    <span class="jan__leg"><span class="jan__nome">{p['nome']}</span><span class="jan__meta">{leg_meta}</span><span class="jan__desc">{p['desc']}</span><span class="jan__ver" aria-hidden="true">Abrir a gaveta</span></span>
  </button></h3>
  <div class="info">
    <p class="info__nome"><span class="mk mk-{s}" aria-hidden="true"></span>{p['nome']}</p>
    <p class="info__desc">{p['desc']}</p> <!-- fonte: site atual — cartão do {p['nome']} (descrição, categoria, data, status e preço iguais ao cartão anterior) -->
    <dl class="info__dl">{dls}</dl>
    <div class="info__acoes">
      <a class="bt bt--pri" href="{p['site']}" target="_blank" rel="noopener" aria-label="Conhecer o {e(p['nome'])} (abre em nova aba)">Conhecer o {p['nome']}</a>
      <a class="bt bt--wa" href="{wa}" target="_blank" rel="noopener" aria-label="Perguntar no WhatsApp sobre o {e(p['nome'])} (abre em nova aba)">{ICO_WA}Perguntar no WhatsApp</a>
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
  <span class="tr__links"><a href="{p['site']}" target="_blank" rel="noopener" aria-label="Conhecer o {e(p['nome'])} (abre em nova aba)">Conhecer</a><a href="{p['logar']}" aria-label="{entrar}, {e(p['nome'])}">{entrar}</a></span></li>'''

ICO_WA = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 0 1-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 0 1-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 0 1 2.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0 0 12.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 0 0 5.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 0 0-3.48-8.413Z"/></svg>'

FAQ = [
 ('O corpfy investe em startups?', 'Não. O corpfy não investe dinheiro em empresas e não recebe projetos de fora. Ele cria os próprios produtos, todos sobre o mesmo motor. Se você tem um problema de negócio que nenhum sistema resolve, conte no WhatsApp: o próximo produto pode sair dele.'),
 ('Já sou cliente. Onde eu entro?', 'Cada produto tem a sua entrada, no endereço produto.corpfy.com/logar: condominio, baterponto, atendeaqui, acompanhaobra, tv, vendeaqui, hospedagem e beleza. O Seevia é um app para Android. No portfólio, cada cartão tem o botão Entrar.'),
 ('Quanto custa?', 'Cada produto tem o seu preço. Vários começam grátis: o baterponto até 2 pessoas, o atendeaqui com 1 atendente, o vendeaqui para 1 usuário, a primeira obra no acompanhaobra e as 2 primeiras unidades no reservarhospedagem. O Corpflix é sob orçamento, e o beleza é orçado depois do diagnóstico.'),
 ('Os produtos são de empresas diferentes?', 'Não. Todos são da mesma empresa e rodam no mesmo motor. Cada um tem nome, site e preço próprios, e você contrata só o que usar.'),
 ('Uso mais de um produto. Tenho um login só?', 'Não. Cada produto tem a sua entrada, e não existe pacote com todos. Você entra em cada um pelo endereço dele.'),
 ('O que é o motor?', 'É o sistema próprio sobre o qual os nove produtos são construídos. A primeira linha dele foi escrita em 2012, e hoje ele roda sistemas usados todos os dias.'),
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
         'description': 'Casa de produtos de software: nove produtos, cada um para um problema, todos sobre o mesmo motor próprio.',
         'contactPoint': {'@type': 'ContactPoint', 'telephone': '+5562985673142', 'contactType': 'sales', 'availableLanguage': 'pt-BR'}},
        {'@type': 'ItemList', '@id': 'https://www.corpfy.com/#portfolio', 'name': 'Portfólio do corpfy', 'numberOfItems': 9, 'itemListElement': itens},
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

def main():
    t = (SRC / 'template.html').read_text()
    entrar = ''.join(
        f'<li><a href="{p["logar"]}" style="--m:{p["cor"]}"><span class="mk mk-{p["slug"]}" aria-hidden="true"></span><span class="em__n">{p["nome"]}</span><span class="em__s">{"Google Play" if p.get("app") else p["host"]}</span></a></li>'
        for p in ([P[8]] + P[:8]))
    rodape = ''.join(
        f'<li style="--m:{p["cor"]}"><a class="rp__n" href="{p["site"]}" target="_blank" rel="noopener">{p["nome"]}</a><a class="rp__e" href="{p["logar"]}" aria-label="{"App Android" if p.get("app") else "Entrar"}, {e(p["nome"])}">{"App Android" if p.get("app") else "Entrar"}</a></li>'
        for p in P)
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details> <!-- fonte: site atual — FAQ (mesmo texto) -->' for q, a in FAQ)
    tr = {k: ''.join(linha_trilha(p) for p in P if p['st'] == k) for k in SELO}
    rep = {
        '%%MARCAS%%': marcas_css(), '%%LOGO%%': logo(), '%%JSONLD%%': jsonld(),
        '%%JANELAS%%': ''.join(janela(i, p) for i, p in enumerate(P)),
        '%%ENTRAR%%': entrar, '%%RODAPE%%': rodape, '%%FAQ%%': faq,
        '%%TR_PILOTO%%': tr['piloto'], '%%TR_NOVO%%': tr['novo'], '%%TR_NOAR%%': tr['no-ar'],
        '%%WA_GERAL%%': WA_GERAL, '%%WA_PROB%%': WA_PROB, '%%ICO_WA%%': ICO_WA,
    }
    for k, v in rep.items():
        t = t.replace(k, v)
    assert '%%' not in t, re.findall(r'%%\w+%%', t)
    OUT.write_text(t)
    print(OUT, len(t.encode()), 'bytes')

main()
