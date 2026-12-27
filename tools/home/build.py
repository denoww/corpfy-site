#!/usr/bin/env python3
"""Gera a home em três línguas: index.html (pt), en/index.html e es/index.html ("Guiado", proposta E aprovada em 26/12/2026). Rode: python3 tools/home/build.py

Tudo que conta produto sai de len(P): título, h1, contagens, JSON-LD, FAQ e catálogo. Produto novo
= um dict a mais em P (e, se quiser, o slug na lista de algum público em FILTROS).
"""
import json, re, urllib.parse, pathlib, html, sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import idiomas  # noqa: E402
import imagens  # noqa: E402
from idiomas import T  # noqa: E402

SITE = pathlib.Path(__file__).resolve().parents[2]
SRC = pathlib.Path(__file__).parent
e = html.escape

NUMERO = (SITE / '.whatsapp').read_text().strip()
WA = f'https://wa.me/{NUMERO}?text='

def wa_txt(url, txt):
    return url.split('?text=')[0] + '?text=' + urllib.parse.quote(txt, safe='')

def wa_geral():
    return wa_txt(WA, T('Olá, vim pelo corpfy e quero ajuda para escolher um sistema.'))


def fone(url):
    """(62) 9304-3053 a partir do wa.me/55DDDNNNNNNNN (é o que o PDF mostra embaixo de "WhatsApp")."""
    d = re.search(r'wa\.me/55(\d\d)(\d+)', url)
    local = f'{d[2][:-4]}-{d[2][-4:]}'
    return f'({d[1]}) {local}' if idiomas.ATUAL == 'pt' else f'+55 {d[1]} {local}'

# ---------------------------------------------------------------- fotos
MIDIA = 'tools/propostas/home-v2/midia/'
# ⚠️ FOTO DA ESCOLA, trocável aqui e só aqui (cartão "Escola", página do Sistema da Escola e catálogo).
# fonte: imagem GERADA que www.sistemadaescola.com.br já publica (crianças do "Colégio Exemplo"), recortada
# sem o texto gravado da página do PDF; liberada pela sessão em 26/12/2026. Nunca foto de aluno real
# nem de escola real; imagem que não esteja publicada no site da escola não entra.
FOTO_ESCOLA = 'tools/propostas/home-v2/E/escola-recorte.jpg'

def nome_foto(orig):
    return pathlib.Path(orig).stem

# ---------------------------------------------------------------- produtos (fonte: site atual do corpfy + PDF do portfólio)
# Campos da página do produto (fonte: tools/propostas/home-v2/copy_do_pdf.txt, o PDF de 22/12/2026 que o Rodrigo
# aprovou): manchete, lede (o parágrafo do PDF), itens (01–04), foto/foco/mini, video, demos. Todos opcionais:
# produto sem foto vira página sem mídia; sem itens, sem lista.
# acesso_rot / acesso_sub (opcionais): rótulo do botão de acesso e a linha de baixo. Padrão "Entrar" + host;
# um app de loja usa, por exemplo, acesso_rot='Baixar', acesso_sub='Google Play'.
P = [
 dict(slug='beleza', nome='Fada', art='a', fonte='briefing 05/12/2026 — o Rodrigo renomeou o beleza para Fada (marca e robô são um só); descrição nova dada por ele; categoria, data, status e preço iguais ao cartão anterior', cor='#8A5A1C', claro='#AF8F65', site='https://fada.corpfy.com', logar='https://fada.corpfy.com/logar', host='fada.corpfy.com',
      st='novo', st_txt='Novo · primeiros clientes', cat='Robôs de WhatsApp', iso='2026-12-04', data='dez 2026', pub_txt='Salão e consultório',
      desc='Cobre a falta de profissional no salão pelo WhatsApp: oferece o turno de quem faltou à equipe e confirma a cobertura.',
      preco='Orçado depois do diagnóstico.',
      wa_msg='Olá, quero conhecer a Fada para o meu salão ou consultório (vim pelo corpfy).',
      manchete='Cobre a falta de profissional no salão',
      lede='Cobre a falta de profissional no salão pelo WhatsApp: oferece o turno de quem faltou à equipe e confirma a cobertura. Abrindo os primeiros clientes.',
      itens=['Cobre a falta de profissional no salão pelo WhatsApp.', 'Oferece o turno de quem faltou à equipe.', 'Confirma a cobertura.'],
      foto=MIDIA + 'p-003-019.jpg', foco='60% 35%', mini=MIDIA + 'p-003-021.jpg',
      video=dict(url='https://fada.corpfy.com/s/video/fada-16x9-v2.mp4', rot='Assistir ao vídeo', dur='0:35')),
 dict(slug='sistemadaescola', nome='Sistema da Escola', fonte='sessão Site escola, 18/12/2026 — frase = meta description de www.sistemadaescola.com.br aprovada pelo Rodrigo; público do BRIEFING.md; sem selo de estágio, sem ano e sem preço (regra da marca)', cor='#011F42', claro='#6B99CD', site='https://www.sistemadaescola.com.br', logar='https://app.sistemadaescola.com.br/logar', host='app.sistemadaescola.com.br',
      st=None, st_txt=None, cat='Gestão escolar', iso=None, data=None, pub_txt='Colégios particulares: Educação Infantil, Fundamental e Médio',
      desc='Gestão escolar para colégios particulares: catraca com rosto ou digital, chamada pronta, boletim e aviso à família.',
      preco='Orçado no WhatsApp.',
      manchete='A escola inteira, num sistema só',
      lede='Gestão escolar para colégios particulares: catraca com rosto ou digital, chamada pronta, boletim e aviso à família. A implantação é acompanhada pela equipe, do equipamento do portão aos primeiros dias de aula.',
      itens=['Catraca com rosto ou digital, que abre de verdade: não é só registro de presença.', 'A chamada é montada pela entrada, e o professor confere.',
             'Notas e boletim pela regra da escola; a família só vê depois que a secretaria publica.', 'Aviso de entrada e saída à família pelo WhatsApp, com nome e hora, sem foto.'],
      foto=FOTO_ESCOLA, foco='50% 22%',
      video=dict(url='https://www.sistemadaescola.com.br/s/video/sistemadaescola-16x9.mp4', rot='Uma manhã no Colégio Exemplo', dur='0:54')),
 dict(slug='reservarhospedagem', nome='reservarhospedagem', cor='#0F766E', claro='#59A09B', site='https://www.reservarhospedagem.app', logar='https://hospedagem.corpfy.com/logar', host='hospedagem.corpfy.com',
      st='piloto', st_txt='Em piloto', cat='Hospedagem', iso='2026-10-01', data='out 2026', pub_txt='Temporada, pousada e hotel pequeno',
      desc='Reserva direta no seu site, limpeza avisada no checkout e acerto com o proprietário. 2 unidades grátis.',
      preco='As 2 primeiras unidades são grátis.',
      manchete='Reservas no seu canal, apartamento entregue pronto',
      lede='Reserva direta no seu site, limpeza avisada no checkout e acerto com o proprietário. Está em piloto: em operação em um condomínio piloto de temporada, e o site de reservas e o acerto com o proprietário são marcados como piloto.',
      itens=['Site de reservas próprio, no endereço do condomínio ou da pousada, com acomodações, fotos, datas, valor e regras da casa.',
             'O hóspede faz o pedido em três passos; ele entra como pré-reserva e a equipe confirma no sistema.',
             'A limpeza é disparada pelo horário de checkout, com checklist com foto para a camareira.',
             'Relatório de acerto por proprietário, em PDF, com o líquido a repassar.'],
      foto=MIDIA + 'p-005-029.jpg', foco='40% 40%', mini=MIDIA + 'p-005-031.jpg'),
 dict(slug='vendeaqui', nome='vendeaqui', cor='#15803D', claro='#57A473', site='https://www.vendeaqui.app', logar='https://vendeaqui.corpfy.com/logar', host='vendeaqui.corpfy.com',
      st='no-ar', st_txt='No ar · conta aberta pela equipe', cat='CRM de vendas', iso='2026-09-13', data='set 2026', pub_txt='Empresa',
      desc='CRM em que o funil anda quando o time registra contato, proposta e venda. Grátis para 1 usuário.',
      preco='Grátis para 1 usuário.',
      manchete='O funil anda sozinho',
      lede='CRM em que o funil anda quando o time registra contato, proposta e venda. A conta é aberta pela equipe, numa conversa.',
      itens=['O lead avança quando a prova é registrada: contato, demonstração, proposta ou venda.', 'O funil nunca regride, e "não atendeu" não marca o lead como perdido.',
             'O botão do lead abre o WhatsApp com a mensagem pronta.', 'Aviso de lead sem primeiro contato para o dono e depois para o gestor, contando só horário útil.'],
      foto=MIDIA + 'p-006-036.jpg', foco='50% 35%', mini=MIDIA + 'p-006-038.jpg'),
 dict(slug='corpflix', nome='Corpflix', cor='#9100FF', claro='#C06EFF', site='https://www.corpflix.com.br', logar='https://tv.corpfy.com/logar', host='tv.corpfy.com',
      st='no-ar', st_txt='No ar · sob orçamento', cat='Mídia indoor', iso='2026-09-11', data='set 2026', pub_txt='Empresa e condomínio',
      desc='TV de mídia indoor: a equipe instala o player, publica o que você manda e acompanha a tela.',
      preco='Sob orçamento.',
      manchete='A tela que trabalha enquanto as pessoas esperam',
      lede='TV de mídia indoor: a equipe instala o player, publica o que você manda e acompanha a tela. Não é preciso comprar servidor: basta uma TV com Android ou um aparelho pequeno ligado a ela.',
      itens=['Você manda a peça pelo WhatsApp (vídeo, imagem, áudio ou recado escrito), e quem publica é a equipe.', 'Cada peça entra nos dias e horários definidos: a promoção do almoço só aparece no almoço.',
             'Tela fora do ar por mais de uma hora vira alerta para a equipe.', 'O conteúdo fica guardado na própria TV: se a internet cai, a tela continua tocando.'],
      foto=MIDIA + 'p-007-043.jpg', foco='50% 40%', mini=MIDIA + 'p-007-045.jpg'),
 dict(slug='acompanhaobra', nome='acompanhaobra', cor='#B45309', claro='#CA8550', site='https://www.acompanhaobra.app', logar='https://acompanhaobra.corpfy.com/logar', host='acompanhaobra.corpfy.com',
      st='no-ar', st_txt='No ar', cat='Gestão de obra', iso='2026-08-20', data='ago 2026', pub_txt='Empresa e condomínio',
      desc='A obra do contrato ao termo de conclusão: cotação, cronograma, medição e aditivo. A primeira é grátis.',
      preco='A primeira obra é grátis.',
      manchete='A obra deixa de morar no WhatsApp',
      lede='A obra do contrato ao termo de conclusão: cotação, cronograma, medição e aditivo. Tudo dentro do sistema, sem planilha paralela.',
      itens=['A cotação gera um link que o fornecedor responde sem criar login; as propostas ficam lado a lado.', 'O aditivo é assinado pelas partes e aplicado na parcela seguinte do empreiteiro.',
             'O pagamento do empreiteiro é por medição, e a retenção de INSS entra na parcela automaticamente.', 'O termo de conclusão exige a assinatura do contratante e do empreiteiro para a obra fechar.'],
      foto=MIDIA + 'p-008-050.jpg', foco='60% 35%', mini=MIDIA + 'p-008-052.jpg'),
 dict(slug='atendeaqui', nome='atendeaqui', cor='#D93B18', claro='#E4745B', site='https://www.atendeaqui.app', logar='https://atendeaqui.corpfy.com/logar', host='atendeaqui.corpfy.com',
      st='no-ar', st_txt='No ar · app iOS e Android', cat='Atendimento', iso='2026-07-11', data='jul 2026', pub_txt='Empresa',
      desc='WhatsApp, chat do site e Telegram numa caixa só, com vários atendentes. Grátis com 1 atendente.',
      preco='Grátis com 1 atendente.',
      manchete='Ninguém fica sem resposta',
      lede='WhatsApp, chat do site e Telegram numa caixa só, com vários atendentes. Quando a conversa sai do roteiro, o robô passa para uma pessoa com o histórico inteiro.',
      itens=['Uma caixa de entrada única junta WhatsApp (quantos números quiser), chat do site e Telegram.', 'O robô passa para o humano com o histórico inteiro: o cliente não repete.',
             'A fila se distribui sozinha: rodízio, menos carregado, ou puxar na mão.', 'Dois relógios de SLA marcam em vermelho quem está esperando demais.'],
      foto=MIDIA + 'p-009-057.jpg', foco='55% 35%', mini=MIDIA + 'p-009-059.jpg'),
 dict(slug='baterponto', nome='baterponto', cor='#7C3AED', claro='#A97DF3', site='https://www.baterponto.app', site_lang={'en': 'https://www.baterponto.app/en/', 'es': 'https://www.baterponto.app/es/'}, logar='https://baterponto.corpfy.com/logar', host='baterponto.corpfy.com',
      st='no-ar', st_txt='No ar · app iOS e Android', cat='Ponto eletrônico', iso='2026-07-10', data='jul 2026', pub_txt='Empresa e condomínio',
      desc='Ponto no celular do funcionário, com o comprovante na tela no mesmo segundo. Grátis até 2 pessoas.',
      preco='Grátis até 2 pessoas.',
      manchete='Ponto no celular, comprovante na tela na hora',
      lede='Ponto no celular do funcionário, com o comprovante na tela no mesmo segundo. Ninguém apaga uma batida: correção é pedido do funcionário, aprovado pelo gestor.',
      itens=['O registro sai com NSR (Número Sequencial de Registro) na tela do funcionário, no mesmo segundo.', 'Correção existe como pedido do funcionário, aprovado pelo gestor, com histórico do antes e depois.',
             'Bate sem sinal, no subsolo ou na obra, com a hora real preservada, e sincroniza depois.', 'Modo kiosk: um tablet na entrada atende quem não tem celular.'],
      foto=MIDIA + 'p-010-064.jpg', foco='35% 40%'),
 dict(slug='seevia', nome='Seevia', cor='#104FD4', claro='#6D94E5', site='https://seevia.com.br', logar='https://play.google.com/store/apps/details?id=br.com.seevia.seevia', host='seevia.com.br',
      acesso_rot='Baixar', acesso_sub='Google Play',
      st='no-ar', st_txt='App Android', cat='Vizinhança solidária', iso='2026-06-13', data='jun 2026', pub_txt='Casa e vizinhança',
      desc='As câmeras da sua casa no celular, ao vivo e gravadas, com os vizinhos que aceitarem ver junto.',
      preco=None,
      manchete='As câmeras da sua casa no celular',
      lede='As câmeras da sua casa no celular, ao vivo e gravadas, com os vizinhos que aceitarem ver junto. A câmera é privada por padrão, e o compartilhamento com a vizinhança depende de aceite.',
      itens=['Câmeras da casa no celular, ao vivo e gravadas.', 'Gravação por movimento na nuvem, com linha do tempo de 24h.',
             'Vizinhança compartilhada por opt-in: a câmera é privada por padrão.', 'Aplicativo para Android, no Google Play.'],
      foto=MIDIA + 'p-011-069.jpg', foco='60% 50%', mini=MIDIA + 'p-011-071.jpg'),
 dict(slug='seucondominio', wa='https://wa.me/556231429759?text=', nome='Seu Condomínio', cor='#00789f', claro='#4A9FBB', site='https://www.seucondominio.com.br', logar='https://condominio.corpfy.com/logar', host='condominio.corpfy.com',
      st='no-ar', st_txt='No ar', cat='Condomínio e administradora', iso=None, data=None, pub_txt='Condomínio e administradora',
      desc='Sistema de condomínio e administradora: financeiro, portaria, app do morador e assembleia online.',
      preco=None,
      manchete='O condomínio inteiro, num só lugar',
      lede='Sistema de condomínio e administradora: financeiro, portaria, app do morador e assembleia online. Feito para síndicos, administradoras de condomínio e conselhos.',
      itens=['Financeiro: cobranças, taxa de condomínio dividida entre as unidades e conferência do extrato do banco.',
             'Portaria: cadastro de acesso por rosto, tag, cartão e placa, e portaria ao vivo com entradas, portões e alertas.',
             'App do morador e chatbot no WhatsApp para os moradores.'],
      foto=MIDIA + 'p-012-076.jpg', foco='50% 50%',
      # fonte: midia.md — vídeo público "Portaria do Futuro" no YouTube (link para fora, sem iframe)
      video=dict(url='https://www.youtube.com/watch?v=gKA4aAbcJWY', rot='Portaria do Futuro', fora=True),
      # fonte: PDF página 13 "Demonstrações por papel" + midia.md (ids do YouTube)
      demos=[('Síndico', 'Previsão orçamentária', 'UOceWj1mH6M', 'p-013-087.jpg'), ('Morador', '2ª via de boleto', 'wU-fJoX-VcI', 'p-013-089.jpg'),
             ('Porteiro', 'Visitantes', 'tUCPZsin3Uk', 'p-013-091.jpg'), ('Contador', 'Inadimplência', 'iBceBrI_aK0', 'p-013-093.jpg'),
             ('Advogado', 'Acordos', 'CBfw9eDmiSc', 'p-013-095.jpg'), ('Acesso biométrico', 'Biometria', '09JJ_pgF9qU', 'p-013-097.jpg')]),
]
SELO = {'novo': 'Novo', 'piloto': 'Em piloto', 'no-ar': 'No ar'}
N = len(P)
N_EXT = idiomas.EXTENSO['pt'][N]
POR_SLUG = {p['slug']: p for p in P}

def acesso(p):
    return T(p.get('acesso_rot', 'Entrar')), p.get('acesso_sub', p['host'])

def wa_de(p):
    msg = T(p['wa_msg']) if p.get('wa_msg') else T('Olá, quero conhecer o {x} (vim pelo corpfy).', x=p['nome'])
    return wa_txt(p.get('wa') or WA, msg)

# ---------------------------------------------------------------- públicos ("Qual é o seu negócio?")
# Cada público vira um cartão da 1ª dobra, um chip da seção escolhida e um ?para=<chave>. A lista de slugs vai
# NA ORDEM: o 1º é o produto principal (página grande), o 2º e o 3º entram em "Também para", os demais viram
# links "Também:". A contagem sai daqui, nunca à mão. As chaves antigas (condominio, salao, escolas, hospedagem,
# empresa, todos) seguem valendo nos links já espalhados.
FILTROS = [
 # fonte: público do BRIEFING.md do Sistema da Escola; atendeaqui e baterponto servem a qualquer empresa
 dict(k='escolas', rot='Escola', s=['sistemadaescola', 'atendeaqui', 'baterponto'], foto=FOTO_ESCOLA, foco='40% 40%'),
 # fonte: "Para quem" do PDF (Seu Condomínio, Seevia, acompanhaobra, Corpflix e baterponto citam condomínio)
 dict(k='condominio', rot='Condomínio', s=['seucondominio', 'seevia', 'acompanhaobra', 'corpflix', 'baterponto'], foto=MIDIA + 'p-007-045.jpg', foco='50% 30%'),
 # fonte: "Para quem" da Fada no PDF (Salão e consultório)
 dict(k='salao', rot='Salão e consultório', s=['beleza', 'atendeaqui', 'baterponto'], foto=MIDIA + 'p-003-020.jpg', foco='50% 25%'),
 # fonte: "Para quem" do PDF (Empresa / Empresa e condomínio)
 dict(k='empresa', rot='Empresa', s=['atendeaqui', 'baterponto', 'vendeaqui', 'corpflix', 'acompanhaobra'], foto=MIDIA + 'p-006-036.jpg', foco='45% 30%'),
 # fonte: acompanhaobra no PDF — categoria "Gestão de obra" (público novo da proposta E, 26/12/2026)
 dict(k='obra', rot='Obra', s=['acompanhaobra'], foto=MIDIA + 'p-008-050.jpg', foco='62% 30%'),
 # fonte: "Para quem" do reservarhospedagem no PDF (Temporada, pousada e hotel pequeno)
 dict(k='hospedagem', rot='Hospedagem', s=['reservarhospedagem', 'atendeaqui', 'baterponto'], foto=MIDIA + 'p-005-031.jpg', foco='55% 35%'),
 # fonte: "Para quem" do Seevia no PDF (Casa e vizinhança) — público novo da proposta E, 26/12/2026
 dict(k='casa', rot='Casa e vizinhança', s=['seevia'], foto=MIDIA + 'p-011-069.jpg', foco='65% 50%'),
]
for _f in FILTROS:
    assert set(_f['s']) <= set(POR_SLUG) and len(set(_f['s'])) == len(_f['s']), _f['k']

def plural(n):
    return T('1 produto') if n == 1 else T('{n} produtos', n=n)

# ---------------------------------------------------------------- ícones
def svg(d, fill=False):
    a = 'fill="currentColor"' if fill else 'fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"'
    return f'<svg class="cf-bt__ico" viewBox="0 0 24 24" {a} aria-hidden="true" focusable="false">{d}</svg>'
ICO_ENTRAR = svg('<path d="M14 4h4a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2h-4M10 16l4-4-4-4M14 12H4"/>')
ICO_SITE = svg('<path d="M7 17L17 7M9 7h8v8"/>')
ICO_SETA = '<svg class="seta" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
ICO_WA = '<svg class="cf-bt__ico" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 0 1-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 0 1-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 0 1 2.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0 0 12.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 0 0 5.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 0 0-3.48-8.413Z"/></svg>'

def icone(p, cls=''):
    return f'<span class="cf-icone mk mk-{p["slug"]}{(" " + cls) if cls else ""}" aria-hidden="true"></span>'

# ---------------------------------------------------------------- 1ª dobra: os cartões de público
def cartoes():
    out = []
    for i, f in enumerate(FILTROS):
        ps = [POR_SLUG[s] for s in f['s']]
        n = len(ps)
        nomes = ' · '.join(p['nome'] for p in ps[:3]) + (f' · +{n - 3}' if n > 3 else '')
        # 1ª dobra: os 3 primeiros cartões carregam já; a foto do 1º é a principal da página
        foto = imagens.img(f['foto'], nome_foto(f['foto']), '(min-width: 1240px) 384px, (min-width: 720px) 31vw, 48vw',
                           lazy=i >= 3, prio=i == 0, estilo=f'object-position:{f["foco"]}')
        out.append(f'''<li class="esc" style="--i:{i}">
      <a class="esc__a" href="#para-{f['k']}" data-para="{f['k']}" aria-label="{e(f['rot'])}: {plural(n)}">
        <span class="esc__foto" aria-hidden="true">{foto}</span>
        <span class="esc__icos" aria-hidden="true">{''.join(icone(p) for p in ps[:3])}</span>
        <span class="esc__rot">{f['rot']}</span>
        <span class="esc__nomes">{nomes}</span>
        {ICO_SETA}
      </a></li>''')
    i = len(FILTROS)
    out.append(f'''<li class="esc esc--cli" style="--i:{i}">
      <a class="esc__a" href="#painel-entrar" data-entrar aria-controls="painel-entrar" aria-expanded="false">
        <span class="esc__icos" aria-hidden="true"><svg class="esc__big" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M14 4h4a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2h-4M10 16l4-4-4-4M14 12H4"/></svg></span>
        <span class="esc__rot">{T('Já sou cliente')}</span>
        <span class="esc__nomes">{T('Entrar no meu produto')}</span>
        {ICO_SETA}
      </a></li>''')
    out.append(f'''<li class="esc esc--todos" style="--i:{i + 1}">
      <a class="esc__a" href="#todos" data-para="todos" aria-label="{T('Ver todos')}: {plural(N)}">
        <span class="esc__mosaico" aria-hidden="true">{''.join(icone(p) for p in P)}</span>
        <span class="esc__rot">{T('Ver todos')}</span>
        <span class="esc__nomes">{plural(N)}</span>
        {ICO_SETA}
      </a></li>''')
    return ''.join(out)

def painel_entrar():
    li = []
    for p in P:
        rot, sub = acesso(p)
        li.append(f'<li class="cf-p--{p["slug"]}"><a class="ent" href="{p["logar"]}" aria-label="{rot}, {e(p["nome"])}">{icone(p, "cf-icone--p")}'
                  f'<span class="ent__t"><b>{p["nome"]}</b><small>{sub}</small></span>{ICO_ENTRAR}</a></li>')
    return ''.join(li)

def indice():
    """Índice "Por negócio" (só sem JS): o cartão leva a #para-<chave>, que lista os produtos daquele público."""
    out = []
    for f in FILTROS:
        lis = ''.join(f'<li><a href="#p-{s}">{icone(POR_SLUG[s], "cf-icone--p")}{POR_SLUG[s]["nome"]}</a></li>' for s in f['s'])
        out.append(f'<div class="ind__l" id="para-{f["k"]}"><h3 class="cf-t3">{f["rot"]}</h3><ul role="list">{lis}</ul></div>')
    return ''.join(out)

def chips():
    out = [f'<a class="cf-chip" href="#para-{f["k"]}" data-para="{f["k"]}">{f["rot"]}<span class="cf-chip__n" aria-hidden="true">{len(f["s"])}</span></a>' for f in FILTROS]
    out.append(f'<a class="cf-chip" href="#todos" data-para="todos">{T('Ver todos')}<span class="cf-chip__n" aria-hidden="true">{N}</span></a>')
    return ''.join(out)

# ---------------------------------------------------------------- página de cada produto (o formato do PDF)
def midia(p):
    if not p.get('foto'):
        return ''
    s = p['slug']
    foto = imagens.img(p['foto'], nome_foto(p['foto']), '(min-width: 1240px) 1200px, 100vw')
    mini = ''
    if p.get('mini'):
        mini = '<div class="cf-midia__mini">' + imagens.img(p['mini'], nome_foto(p['mini']), '(min-width: 1024px) 300px, 26vw') + '</div>'
    play = ''
    v = p.get('video')
    if v and v.get('fora'):
        play = (f'<a class="cf-play" href="{v["url"]}" target="_blank" rel="noopener" aria-label="{e(T('Assistir ao vídeo: {x} (YouTube, abre em nova aba)', x=v["rot"]))}"></a>'
                f'<span class="rotulo-video cf-play-rotulo" aria-hidden="true">{v["rot"]}</span>')
    elif v:
        play = (f'<button type="button" class="cf-play" data-video="{v["url"]}" aria-label="{e(T('Assistir ao vídeo: {x}, {dur}', x=v["rot"], dur=v["dur"]))}"></button>'
                f'<span class="rotulo-video cf-play-rotulo" aria-hidden="true">{v["rot"]}<time>{v["dur"]}</time></span>')
    return f'''<div class="cf-midia prod__midia" style="--cf-foco:{p.get('foco', '50% 40%')}">
      {foto}
      <span class="cf-midia__canto"><span class="cf-selo-cat">{p['cat']}</span></span>
      {mini}{play}
    </div>'''

def com_artigo(p):
    return (p.get('art', 'o') + ' ' if idiomas.ATUAL == 'pt' else '') + p['nome']

def acoes(p, grande=True):
    wa = wa_de(p)
    rot, sub = acesso(p)
    host_site = p['site'].split('://', 1)[1].rstrip('/')
    return f'''<div class="cf-acoes">
      <a class="cf-bt cf-bt--wa{' cf-bt--grande' if grande else ''}" href="{wa}" target="_blank" rel="noopener" aria-label="{e(T('WhatsApp sobre {x}, {fone} (abre em nova aba)', x=com_artigo(p), fone=fone(wa)))}">{ICO_WA}<span class="cf-bt__txt">WhatsApp<span class="cf-bt__sub">{fone(wa)}</span></span></a>
      <a class="cf-bt cf-bt--fantasma" href="{p['site']}" target="_blank" rel="noopener" aria-label="{e(T('Site: {x}, {host} (abre em nova aba)', x=p['nome'], host=host_site))}">{ICO_SITE}<span class="cf-bt__txt">{T('Site')}<span class="cf-bt__sub">{host_site}</span></span></a>
      <a class="cf-bt cf-bt--fantasma" href="{p['logar']}" aria-label="{rot}, {e(p['nome'])}">{ICO_ENTRAR}<span class="cf-bt__txt">{rot}<span class="cf-bt__sub">{sub}</span></span></a>
    </div>'''

def demos(p):
    if not p.get('demos'):
        return ''
    cs = ''.join(
        f'<a class="cf-demo" href="https://www.youtube.com/watch?v={yt}" target="_blank" rel="noopener" aria-label="{e(T('Demonstração para {papel}: {x} (YouTube, abre em nova aba)', papel=papel.lower(), x=tit))}">'
        f'<span class="cf-demo__poster">{imagens.img(MIDIA + arq, nome_foto(arq), "(min-width: 1024px) 190px, 45vw")}<span class="cf-play cf-play--peq" aria-hidden="true"></span></span>'
        f'<span class="cf-olho cf-olho--neutro">{papel}</span><span class="demo__t">{tit}</span></a>'
        for papel, tit, yt, arq in p['demos'])
    return f'<div class="prod__demos"><p class="cf-olho cf-olho--produto">{T('Demonstrações por papel')}</p><div class="demos">{cs}</div></div>'

def artigo(p):
    s = p['slug']
    fonte = p.get('fonte', 'site atual — cartão do ' + p['nome'] + ' (descrição, categoria, data, status e preço iguais ao cartão anterior)')
    selo = f'<span class="cf-selo cf-selo--{p["st"]}">{T(SELO[p["st"]])}</span>' if p['st'] else ''
    itens = ''
    if p.get('itens'):
        itens = '<ol class="prod__itens" role="list">' + ''.join(
            f'<li class="cf-item"><span class="cf-item__n">{n:02d}</span><span>{t}</span></li>' for n, t in enumerate(p['itens'], 1)) + '</ol>'
    preco = f'<p class="cf-preco">{p["preco"]}</p>' if p.get('preco') else ''
    aviso = ''  # fora do pt: o que o clique abre ainda está em português (só o baterponto tem site em en/es)
    if idiomas.ATUAL != 'pt' and not p.get('site_lang'):
        aviso = f'<p class="cf-meta prod__pt">{T("Site e vídeo em português." if p.get("video") else "Site em português.")}</p>'
    return f'''
<article class="prod cf-p--{s}" id="p-{s}" data-slug="{s}" aria-labelledby="t-{s}">
  {midia(p)}
  <div class="prod__corpo">
    <div class="prod__cab">
      {icone(p, 'cf-icone--g prod__icone')}
      <div class="prod__nome">
        <h3 class="cf-t1" id="t-{s}">{p['nome']}</h3>
        <p class="cf-para-quem">{p['pub_txt']}</p>
      </div>
      {selo}
    </div>
    <div class="prod__txt">
      <h4 class="cf-t2">{p.get('manchete') or p['cat']}</h4> <!-- fonte: copy_do_pdf.txt — página do {p['nome']} -->
      <p class="cf-lede">{p.get('lede') or p['desc']}</p> <!-- fonte: copy_do_pdf.txt (parágrafo do PDF); a 1ª frase = {fonte} -->
    </div>
    {itens} <!-- fonte: copy_do_pdf.txt — itens 01 a 04 da página do {p['nome']} -->
    {demos(p)}
    <div class="prod__pe">
      {preco}
      {acoes(p)}
      {aviso}
    </div>
  </div>
</article>'''

def catalogo():
    out = []
    for i, p in enumerate(P):
        rot, _ = acesso(p)
        selo = f'<span class="cf-cartao__canto"><span class="cf-selo cf-selo--{p["st"]}">{T(SELO[p["st"]])}</span></span>' if p['st'] else ''
        foto = ''
        if p.get('foto'):
            foto = (f'<div class="cf-midia cf-midia--no-cartao cf-cartao__midia" style="--cf-foco:{p.get("foco", "50% 40%")}">'
                    + imagens.img(p['foto'], nome_foto(p['foto']), '(min-width: 1240px) 384px, (min-width: 720px) 48vw, 100vw') + '</div>')
        out.append(f'''<article class="cf-cartao cf-p--{p['slug']} tod" style="--i:{i}">
    {foto}{selo}
    <div class="cf-cartao__corpo">
      {icone(p, 'cf-cartao__icone')}
      <h3 class="cf-t3"><a class="cf-cartao__link" href="#p-{p['slug']}" data-p="{p['slug']}">{p['nome']}</a></h3>
      <p class="cf-cartao__cat">{p['cat']}</p>
      <p class="cf-cartao__txt">{p['desc']}</p> <!-- fonte: site atual — descrição do cartão do {p['nome']} -->
      <div class="cf-cartao__pe">
        <a class="cf-bt cf-bt--wa" href="{wa_de(p)}" target="_blank" rel="noopener" aria-label="{e(T('WhatsApp sobre {x} (abre em nova aba)', x=com_artigo(p)))}">{ICO_WA}WhatsApp</a>
        <a class="cf-bt cf-bt--fantasma" href="{p['logar']}" aria-label="{rot}, {e(p['nome'])}">{rot}</a>
      </div>
    </div>
  </article>''')
    return ''.join(out)

# ---------------------------------------------------------------- dúvidas
FAQ_PT = [
 ('O corpfy investe em startups?', 'Não. O corpfy não investe dinheiro em empresas e não recebe projetos de fora. Ele cria os próprios produtos, todos sobre o mesmo motor. Se você tem um problema de negócio que nenhum sistema resolve, conte no WhatsApp: o próximo produto pode sair dele.'),
 ('Já sou cliente. Onde eu entro?', 'Cada produto tem a sua entrada, no endereço produto.corpfy.com/logar: condominio, baterponto, atendeaqui, acompanhaobra, tv, vendeaqui, hospedagem e fada. O Sistema da Escola entra por app.sistemadaescola.com.br, e o Seevia é um app para Android. No portfólio, cada cartão tem o botão Entrar.'),
 ('Quanto custa?', 'Cada produto tem o seu preço. Vários começam grátis: o baterponto até 2 pessoas, o atendeaqui com 1 atendente, o vendeaqui para 1 usuário, a primeira obra no acompanhaobra e as 2 primeiras unidades no reservarhospedagem. O Corpflix é sob orçamento, a Fada é orçada depois do diagnóstico, e o Sistema da Escola é orçado no WhatsApp.'),
 ('Os produtos são de empresas diferentes?', 'Não. Todos são da mesma empresa e rodam no mesmo motor. Cada um tem nome, site e preço próprios, e você contrata só o que usar.'),
 ('Uso mais de um produto. Tenho um login só?', 'Não. Cada produto tem a sua entrada, e não existe pacote com todos. Você entra em cada um pelo endereço dele.'),
 ('O que é o motor?', 'É o sistema próprio sobre o qual os {n_ext} produtos são construídos. A primeira linha dele foi escrita em 2012, e hoje ele roda sistemas usados todos os dias.'),
 ('Não sei qual produto serve para mim. E agora?', 'Chame no WhatsApp e conte o que acontece no seu negócio. A gente indica o produto certo, ou diz com franqueza que nenhum resolve ainda.'),
]

def jsonld():
    itens = []
    for n, p in enumerate(P, 1):
        d = (T('Em piloto. ') if p['st'] == 'piloto' else '') + p['desc']
        itens.append({'@type': 'ListItem', 'position': n, 'item': {'@type': 'Service', 'name': p['nome'], 'url': p['site'], 'description': d}})
    g = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Organization', '@id': 'https://www.corpfy.com/#org', 'name': 'corpfy', 'url': 'https://www.corpfy.com/',
         'logo': 'https://www.corpfy.com/s/img/corpfy-logo.svg',
         'description': T('Casa de produtos de software: {n_ext} produtos, cada um para um problema, todos sobre o mesmo motor próprio.', n_ext=N_EXT),
         'contactPoint': {'@type': 'ContactPoint', 'telephone': f'+{NUMERO}', 'contactType': 'sales', 'availableLanguage': 'pt-BR'}},
        {'@type': 'ItemList', '@id': 'https://www.corpfy.com/#portfolio', 'name': T('Portfólio do corpfy'), 'numberOfItems': N, 'itemListElement': itens},
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]},
    ]}
    return json.dumps(g, ensure_ascii=False, separators=(',', ':'))

def marcas_css():
    out = []
    for p in P:
        svgt = (SITE / 'assets/marcas' / f"{p['slug']}.svg").read_text()
        svgt = re.sub(r'<title>.*?</title>', '', svgt)
        svgt = re.sub(r'\s+', ' ', svgt).strip().replace('"', "'")
        enc = urllib.parse.quote(svgt, safe=" '=:/,.-()#;").replace('#', '%23')
        out.append(f'.mk-{p["slug"]}{{background-color:{p["cor"]};background-image:url("data:image/svg+xml,{enc}")}}')
        out.append(f'.cf-p--{p["slug"]}{{--cf-p:{p["cor"]};--cf-p-claro:{p.get("claro", "#1DB954")}}}')
    return '\n'.join(out)

def sem_notas(t):
    """Tira do HTML publicado os comentários de HTML, CSS e JS (são notas internas; ficam só aqui no fonte)."""
    t = re.sub(r'(<(style|script)\b[^>]*>)(.*?)(</\2>)',
               lambda m: m[1] + (m[3] if 'json' in m[1] else re.sub(r'/\*.*?\*/', '', m[3], flags=re.S)) + m[4], t, flags=re.S)
    t = re.sub(r'<!--.*?-->', '', t, flags=re.S)
    t = re.sub(r'[ \t]+$', '', t, flags=re.M)
    t = re.sub(r'\n{3,}', '\n\n', t)
    assert '<!--' not in t and '/*' not in t, 'sobrou comentário no HTML publicado'
    return t

CAMPOS = ('cat', 'pub_txt', 'desc', 'preco', 'manchete', 'lede')

def traduzir(p):
    """Cópia do produto na língua atual (nome de marca, cores, links e fotos não mudam)."""
    q = dict(p)
    for c in CAMPOS:
        if p.get(c):
            q[c] = T(p[c])
    if p.get('itens'):
        q['itens'] = [T(t) for t in p['itens']]
    if p.get('video'):
        q['video'] = dict(p['video'], rot=T(p['video']['rot']))
    if p.get('demos'):
        q['demos'] = [(T(papel), T(tit), yt, arq) for papel, tit, yt, arq in p['demos']]
    q['site'] = p.get('site_lang', {}).get(idiomas.ATUAL, p['site'])
    return q

P_PT, FILTROS_PT = P, FILTROS
URL = 'https://www.corpfy.com/'

def seletor(cls):
    """Links das três línguas. O idioma.js grava a escolha (data-idioma); sem JS são links comuns."""
    out = []
    for l in idiomas.LINGUAS:
        cur = ' aria-current="true"' if l == idiomas.ATUAL else ''
        out.append(f'<li><a href="/{idiomas.CAMINHO[l]}" data-idioma="{l}" hreflang="{idiomas.HTML_LANG[l]}" lang="{idiomas.HTML_LANG[l]}"{cur}>{idiomas.NOME[l]}</a></li>')
    return f'<ul class="{cls}">{"".join(out)}</ul>'

def pagina(lingua):
    global P, FILTROS, POR_SLUG, N_EXT, FAQ
    idiomas.ATUAL = lingua
    N_EXT = idiomas.EXTENSO[lingua][N]
    P = [traduzir(p) for p in P_PT]
    POR_SLUG = {p['slug']: p for p in P}
    FILTROS = [dict(f, rot=T(f['rot'])) for f in FILTROS_PT]
    FAQ = [(T(q), T(a, n_ext=N_EXT) if '{' in a else T(a)) for q, a in FAQ_PT]
    num = {'n': N, 'n_ext': N_EXT, 'N': N_EXT[:1].upper() + N_EXT[1:]}

    t = (SRC / 'template.html').read_text()
    # [[frase]] no template = texto da página, traduzido pelo idiomas.py
    t = re.sub(r'\[\[(.+?)\]\]', lambda m: T(m[1], **(num | {'fone': fone(WA)})) if '{' in m[1] else T(m[1]), t)
    entrar = ''.join(
        f'<li><a href="{p["logar"]}" class="cf-p--{p["slug"]}">{icone(p)}<span class="em__n">{p["nome"]}</span><span class="em__s">{acesso(p)[1]}</span></a></li>'
        for p in ([q for q in P if q['slug'] == 'seucondominio'] + [q for q in P if q['slug'] != 'seucondominio']))
    rodape = ''.join(
        f'<li><a class="rp__n" href="{p["site"]}" target="_blank" rel="noopener">{p["nome"]}</a><a class="rp__e" href="{p["logar"]}" aria-label="{acesso(p)[0]}, {e(p["nome"])}">{acesso(p)[0]}</a></li>'
        for p in P)
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details> <!-- fonte: site atual — FAQ (mesmo texto) -->' for q, a in FAQ)
    pub = {f['k']: {'rot': f['rot'], 's': f['s']} for f in FILTROS}
    nomes = {p['slug']: p['nome'] for p in P}
    # frases que o JS monta; {n} e {x} são trocados no navegador
    txt = {'um': T('1 produto'), 'varios': T('{n} produtos'), 'tambem_para': T('Também para {x}'), 'tambem': T('Também:'),
           'wa': T('WhatsApp sobre {x} (abre em nova aba)')}
    hreflang = '\n'.join(f'<link rel="alternate" hreflang="{h}" href="{URL}{idiomas.CAMINHO[l]}" />'
                         for h, l in [(idiomas.HTML_LANG[l], l) for l in idiomas.LINGUAS] + [('x-default', 'en')])
    og_alt = '\n'.join(f'<meta property="og:locale:alternate" content="{idiomas.OG_LOCALE[l]}" />' for l in idiomas.LINGUAS if l != lingua)
    rep = {
        '%%LANG%%': idiomas.HTML_LANG[lingua], '%%LG%%': lingua.upper(), '%%LINGUA%%': idiomas.NOME[lingua], '%%URL%%': URL + idiomas.CAMINHO[lingua],
        '%%HREFLANG%%': hreflang, '%%OG_LOCALE%%': idiomas.OG_LOCALE[lingua], '%%OG_ALT%%': og_alt,
        '%%OG_IMG%%': 's/img/og.png' if lingua == 'pt' else f's/img/og-{lingua}.png',
        '%%IDIOMAS_TOPO%%': seletor('em__id'), '%%IDIOMAS_RODAPE%%': seletor('rp__id'), '%%PRIVACIDADE%%': idiomas.PRIVACIDADE[lingua],
        '%%PERGUNTA%%': re.sub(r'([¿?])', r'<span>\1</span>', T('Qual é o seu negócio?')),
        '%%MARCAS%%': marcas_css(), '%%JSONLD%%': jsonld(),
        '%%CARTOES%%': cartoes(), '%%PAINEL_ENTRAR%%': painel_entrar(), '%%INDICE%%': indice(), '%%CHIPS%%': chips(),
        '%%PRODUTOS%%': ''.join(artigo(p) for p in P), '%%CATALOGO%%': catalogo(),
        '%%ENTRAR%%': entrar, '%%RODAPE%%': rodape, '%%FAQ%%': faq,
        '%%PUB_JSON%%': json.dumps(pub, ensure_ascii=False), '%%NOMES_JSON%%': json.dumps(nomes, ensure_ascii=False),
        '%%TXT_JSON%%': json.dumps(txt, ensure_ascii=False),
        '%%WA_GERAL%%': wa_geral(), '%%WA_FONE%%': fone(WA), '%%ICO_WA%%': ICO_WA, '%%ICO_ENTRAR%%': ICO_ENTRAR,
    }
    for k, v in rep.items():
        t = t.replace(k, v)
    assert '%%' not in t, re.findall(r'%%\w+%%', t)
    assert '[[' not in t, re.findall(r'\[\[.{0,60}', t)
    if lingua != 'pt':  # /en/ e /es/ são pastas: o caminho relativo dos arquivos vira absoluto
        t = re.sub(r'(?<=["\s])(?=(?:s/img|assets|portfolio)/|llms\.txt"|sitemap\.xml")', '/', t)
    return sem_notas(t)

def main():
    prontas = {l: pagina(l) for l in idiomas.LINGUAS}
    idiomas.confere()
    for l, t in prontas.items():
        out = SITE / idiomas.CAMINHO[l] / 'index.html'
        out.parent.mkdir(exist_ok=True)
        out.write_text(t)
        print(out, len(t.encode()), 'bytes')
    imagens.limpar()

main()
