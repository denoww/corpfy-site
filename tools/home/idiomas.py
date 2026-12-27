"""Textos da home em inglês e espanhol (27/12/2026). O português do build.py/template.html é a fonte.

A chave é a frase em português, IDÊNTICA à da fonte; o valor é (inglês dos EUA, espanhol da Colômbia, com "tú").
Frase nova ou mudada em português sem tradução aqui DERRUBA o build (T() acusa todas de uma vez no fim).
Nome de marca não se traduz. Termos de condomínio: config/i18n/glossario/{en-US,es-CO}.yml do repo do ERP.
Vale a mesma regra de copy do site: sem emoji, sem exclamação, sem promessa que o português não faz.
"""
LINGUAS = ('pt', 'en', 'es')
HTML_LANG = {'pt': 'pt-BR', 'en': 'en', 'es': 'es'}
OG_LOCALE = {'pt': 'pt_BR', 'en': 'en_US', 'es': 'es_CO'}
NOME = {'pt': 'Português', 'en': 'English', 'es': 'Español'}
CAMINHO = {'pt': '', 'en': 'en/', 'es': 'es/'}
PRIVACIDADE = {'pt': 'privacidade/', 'en': '/en/privacy/', 'es': '/es/privacidad/'}
EXTENSO = {
 'pt': ['zero', 'um', 'dois', 'três', 'quatro', 'cinco', 'seis', 'sete', 'oito', 'nove', 'dez', 'onze', 'doze', 'treze',
        'catorze', 'quinze', 'dezesseis', 'dezessete', 'dezoito', 'dezenove', 'vinte'],
 'en': ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen',
        'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen', 'twenty'],
 'es': ['cero', 'un', 'dos', 'tres', 'cuatro', 'cinco', 'seis', 'siete', 'ocho', 'nueve', 'diez', 'once', 'doce', 'trece',
        'catorce', 'quince', 'dieciséis', 'diecisiete', 'dieciocho', 'diecinueve', 'veinte'],
}

TR = {
 # ---- cabeça
 'corpfy · {n} produtos de software sobre 1 motor': ('corpfy · {n} software products on 1 engine', 'corpfy · {n} productos de software sobre 1 motor'),
 'O corpfy cria produtos de software, cada um para um problema: ponto, atendimento, obra, vendas, TV, hospedagem, condomínio. Todos sobre um motor próprio.': (
  'corpfy builds software products, one for each problem: time clock, support, construction, sales, TV, lodging, condos. All on our own engine.',
  'corpfy crea productos de software, uno para cada problema: asistencia, atención, obra, ventas, TV, hospedaje, condominio. Todos sobre un motor propio.'),
 'corpfy · {N} produtos de software sobre um motor': ('corpfy · {N} software products on one engine', 'corpfy · {N} productos de software sobre un motor'),
 'Uma casa de produtos de software. {N} produtos, cada um para um problema, todos sobre o mesmo motor próprio.': (
  'A house of software products. {N} products, one for each problem, all on the same engine we built ourselves.',
  'Una casa de productos de software. {N} productos, uno para cada problema, todos sobre el mismo motor propio.'),
 # ---- topo e navegação
 'Pular para o conteúdo': ('Skip to content', 'Saltar al contenido'),
 'corpfy, início': ('corpfy, home', 'corpfy, inicio'),
 'Seções': ('Sections', 'Secciones'),
 'Qual é o seu negócio?': ('What is your business?', '¿Cuál es tu negocio?'),
 'Ver todos': ('See all', 'Ver todos'),
 'Dúvidas': ('Questions', 'Preguntas'),
 'Blog': ('Blog (in Portuguese)', 'Blog (en portugués)'),
 'Idioma': ('Language', 'Idioma'),
 'Entrar': ('Sign in', 'Entrar'),
 'Baixar': ('Download', 'Descargar'),
 'Entrar no seu produto': ('Sign in to your product', 'Entrar a tu producto'),
 'Já é cliente? Entrar em:': ('Already a customer? Sign in to:', '¿Ya eres cliente? Entrar a:'),
 'Falar no WhatsApp com o corpfy (abre em nova aba)': ('Chat with corpfy on WhatsApp (opens in a new tab)', 'Hablar con corpfy por WhatsApp (se abre en otra pestaña)'),
 # ---- 1ª dobra
 'corpfy · casa de produtos de software': ('corpfy · a house of software products', 'corpfy · casa de productos de software'),
 '{N} produtos de software sobre': ('{N} software products on', '{N} productos de software sobre'),
 'um motor': ('one engine', 'un motor'),
 'Cada produto resolve um problema do seu negócio. Todos rodam sobre o mesmo motor próprio, com a primeira linha escrita em 2012.': (
  'Each product solves one problem in your business. They all run on the same engine, built in-house, with its first line written in 2012.',
  'Cada producto resuelve un problema de tu negocio. Todos funcionan sobre el mismo motor propio, con la primera línea escrita en 2012.'),
 'Já sou cliente': ("I'm already a customer", 'Ya soy cliente'),
 'Entrar no meu produto': ('Sign in to my product', 'Entrar a mi producto'),
 'Fechar': ('Close', 'Cerrar'),
 'Produtos': ('Products', 'Productos'),
 'Por negócio': ('By business', 'Por negocio'),
 'Trocar de negócio': ('Change business', 'Cambiar de negocio'),
 'Para quem': ('Who it is for', 'Para quién'),
 'Outros negócios': ('Other businesses', 'Otros negocios'),
 '1 produto': ('1 product', '1 producto'),
 '{n} produtos': ('{n} products', '{n} productos'),
 'Também para {x}': ('Also for {x}', 'También para {x}'),
 'Também:': ('Also:', 'También:'),
 'WhatsApp sobre {x} (abre em nova aba)': ('WhatsApp about {x} (opens in a new tab)', 'WhatsApp sobre {x} (se abre en otra pestaña)'),
 # ---- públicos
 'Escola': ('School', 'Colegio'),
 'Condomínio': ('Condominium', 'Condominio'),
 'Salão e consultório': ('Salon and clinic', 'Salón y consultorio'),
 'Empresa': ('Company', 'Empresa'),
 'Obra': ('Construction', 'Obra'),
 'Hospedagem': ('Lodging', 'Hospedaje'),
 'Casa e vizinhança': ('Home and neighborhood', 'Casa y vecindario'),
 'Empresa e condomínio': ('Companies and condominiums', 'Empresa y condominio'),
 'Condomínio e administradora': ('Condominiums and management companies', 'Condominio y administradora'),
 'Temporada, pousada e hotel pequeno': ('Vacation rentals, inns and small hotels', 'Alquiler vacacional, posada y hotel pequeño'),
 'Colégios particulares: Educação Infantil, Fundamental e Médio': ('Private schools, from preschool to high school', 'Colegios privados: preescolar, primaria, secundaria y media'),
 # ---- fechos
 'Todos os produtos': ('All products', 'Todos los productos'),
 'Você contrata só o que usar: não existe pacote com todos nem login único.': (
  'You sign up only for the products you use: there is no all-in-one bundle and no single login.',
  'Contratas solo lo que uses: no existe un paquete con todos ni un acceso único.'),
 'Perguntas frequentes': ('Frequently asked questions', 'Preguntas frecuentes'),
 'Não sabe qual produto serve para você?': ('Not sure which product fits you?', '¿No sabes qué producto te sirve?'),
 'Chame no WhatsApp e conte o que acontece no seu negócio. A gente indica o produto certo, ou diz com franqueza que nenhum resolve ainda.': (
  'Message us on WhatsApp and tell us what is going on in your business. We will point you to the right product, or tell you frankly that none of them solves it yet.',
  'Escríbenos por WhatsApp y cuéntanos qué pasa en tu negocio. Te indicamos el producto correcto, o te decimos con franqueza que ninguno lo resuelve todavía.'),
 'Falar no WhatsApp com o corpfy, {fone} (abre em nova aba)': ('Chat with corpfy on WhatsApp, {fone} (opens in a new tab)', 'Hablar con corpfy por WhatsApp, {fone} (se abre en otra pestaña)'),
 'Já é cliente? Entre no seu produto': ('Already a customer? Sign in to your product', '¿Ya eres cliente? Entra a tu producto'),
 'Privacidade': ('Privacy', 'Privacidad'),
 'Portfólio em PDF': ('Portfolio PDF (in Portuguese)', 'Portafolio en PDF (en portugués)'),
 'Um problema,': ('One problem,', 'Un problema,'),
 'um produto.': ('one product.', 'un producto.'),
 'Nós não investimos. Nós construímos.': ("We don't invest. We build.", 'No invertimos. Construimos.'),
 'corpfy · {n_ext} produtos sobre um motor próprio': ('corpfy · {n_ext} products on our own engine', 'corpfy · {n_ext} productos sobre un motor propio'),
 # ---- página de produto (rótulos)
 'Novo': ('New', 'Nuevo'), 'Em piloto': ('Pilot', 'En piloto'), 'No ar': ('Live', 'En línea'),
 'WhatsApp sobre {x}, {fone} (abre em nova aba)': ('WhatsApp about {x}, {fone} (opens in a new tab)', 'WhatsApp sobre {x}, {fone} (se abre en otra pestaña)'),
 'Preço': ('Price', 'Precio'),
 'Site': ('Website', 'Sitio'),
 'Site: {x}, {host} (abre em nova aba)': ('{x} website, {host} (opens in a new tab)', 'Sitio de {x}, {host} (se abre en otra pestaña)'),
 'Assistir ao vídeo: {x}, {dur}': ('Watch the video: {x}, {dur}', 'Ver el video: {x}, {dur}'),
 'Assistir ao vídeo: {x} (YouTube, abre em nova aba)': ('Watch the video: {x} (YouTube, opens in a new tab)', 'Ver el video: {x} (YouTube, se abre en otra pestaña)'),
 'Demonstrações por papel': ('Demos by role', 'Demostraciones por rol'),
 'Demonstração para {papel}: {x} (YouTube, abre em nova aba)': ('Demo for {papel}: {x} (YouTube, opens in a new tab)', 'Demostración para {papel}: {x} (YouTube, se abre en otra pestaña)'),
 'Site em português.': ('The product website is in Portuguese.', 'El sitio del producto está en portugués.'),
 'Site e vídeo em português.': ('The product website and video are in Portuguese.', 'El sitio y el video del producto están en portugués.'),
 'Em piloto. ': ('Pilot. ', 'En piloto. '),
 # ---- mensagens do WhatsApp (quem envia é o visitante)
 'Olá, vim pelo corpfy e quero ajuda para escolher um sistema.': ('Hi, I came from corpfy and I would like help choosing a system.', 'Hola, vengo de corpfy y quiero ayuda para elegir un sistema.'),
 'Olá, quero conhecer o {x} (vim pelo corpfy).': ('Hi, I would like to know more about {x} (via corpfy).', 'Hola, quiero conocer {x} (vengo de corpfy).'),
 'Olá, quero conhecer a Fada para o meu salão ou consultório (vim pelo corpfy).': ('Hi, I would like to know more about Fada for my salon or clinic (via corpfy).', 'Hola, quiero conocer Fada para mi salón o consultorio (vengo de corpfy).'),
 # ---- Fada
 'Robôs de WhatsApp': ('WhatsApp bots', 'Robots de WhatsApp'),
 'Cobre a falta de profissional no salão pelo WhatsApp: oferece o turno de quem faltou à equipe e confirma a cobertura.': (
  'Finds cover for absent salon staff over WhatsApp: it offers the open shift to the team and confirms who will cover it.',
  'Cubre la ausencia de un profesional del salón por WhatsApp: ofrece al equipo el turno de quien faltó y confirma el reemplazo.'),
 'Orçado depois do diagnóstico.': ('Quoted after an assessment.', 'Se cotiza después del diagnóstico.'),
 'Cobre a falta de profissional no salão': ('Finds cover when salon staff are out', 'Cubre la ausencia de un profesional en el salón'),
 'Cobre a falta de profissional no salão pelo WhatsApp: oferece o turno de quem faltou à equipe e confirma a cobertura. Abrindo os primeiros clientes.': (
  'Finds cover for absent salon staff over WhatsApp: it offers the open shift to the team and confirms who will cover it. Now taking its first customers.',
  'Cubre la ausencia de un profesional del salón por WhatsApp: ofrece al equipo el turno de quien faltó y confirma el reemplazo. Ya recibe a sus primeros clientes.'),
 'Cobre a falta de profissional no salão pelo WhatsApp.': ('Finds cover for salon staff absences over WhatsApp.', 'Cubre la ausencia de un profesional del salón por WhatsApp.'),
 'Oferece o turno de quem faltou à equipe.': ('Offers the open shift to the team.', 'Ofrece al equipo el turno de quien faltó.'),
 'Confirma a cobertura.': ('Confirms who will cover it.', 'Confirma el reemplazo.'),
 'Assistir ao vídeo': ('Watch the video', 'Ver el video'),
 # ---- Sistema da Escola
 'Gestão escolar': ('School management', 'Gestión escolar'),
 'Gestão escolar para colégios particulares: catraca com rosto ou digital, chamada pronta, boletim e aviso à família.': (
  'School management for private schools: face or fingerprint turnstile, attendance ready to check, report cards and family alerts.',
  'Gestión escolar para colegios privados: torniquete con rostro o huella, asistencia lista, boletín de notas y aviso a la familia.'),
 'Orçado no WhatsApp.': ('Quoted on WhatsApp.', 'Se cotiza por WhatsApp.'),
 'A escola inteira, num sistema só': ('The whole school in a single system', 'Todo el colegio en un solo sistema'),
 'Gestão escolar para colégios particulares: catraca com rosto ou digital, chamada pronta, boletim e aviso à família. A implantação é acompanhada pela equipe, do equipamento do portão aos primeiros dias de aula.': (
  'School management for private schools: face or fingerprint turnstile, attendance ready to check, report cards and family alerts. Our team supports you through the rollout, from the gate equipment to the first days of class.',
  'Gestión escolar para colegios privados: torniquete con rostro o huella, asistencia lista, boletín de notas y aviso a la familia. Nuestro equipo acompaña la implementación, desde los dispositivos de la entrada hasta los primeros días de clase.'),
 'Catraca com rosto ou digital, que abre de verdade: não é só registro de presença.': (
  'Face or fingerprint turnstile that actually opens: it is not just an attendance log.', 'Torniquete con rostro o huella que abre de verdad: no es solo un registro de asistencia.'),
 'A chamada é montada pela entrada, e o professor confere.': ('Attendance is built from who came in, and the teacher checks it.', 'La asistencia se arma con el ingreso, y el profesor la revisa.'),
 'Notas e boletim pela regra da escola; a família só vê depois que a secretaria publica.': (
  "Grades and report cards follow the school's own rules; families see them only after the school office publishes.",
  'Notas y boletín según la regla del colegio; la familia solo los ve después de que la secretaría los publica.'),
 'Aviso de entrada e saída à família pelo WhatsApp, com nome e hora, sem foto.': (
  'Arrival and departure alerts to the family on WhatsApp, with name and time, no photo.', 'Aviso de entrada y salida a la familia por WhatsApp, con nombre y hora, sin foto.'),
 'Uma manhã no Colégio Exemplo': ('A morning at Colégio Exemplo', 'Una mañana en el Colégio Exemplo'),
 # ---- reservarhospedagem
 'Reserva direta no seu site, limpeza avisada no checkout e acerto com o proprietário. 2 unidades grátis.': (
  'Direct bookings on your own site, housekeeping alerted at checkout and owner payouts. 2 units free.', 'Reserva directa en tu sitio, limpieza avisada en el checkout y liquidación con el propietario. 2 unidades gratis.'),
 'As 2 primeiras unidades são grátis.': ('The first 2 units are free.', 'Las 2 primeras unidades son gratis.'),
 'Reservas no seu canal, apartamento entregue pronto': ('Bookings on your own channel, apartment handed over ready', 'Reservas en tu canal, apartamento entregado listo'),
 'Reserva direta no seu site, limpeza avisada no checkout e acerto com o proprietário. Está em piloto: em operação em um condomínio piloto de temporada, e o site de reservas e o acerto com o proprietário são marcados como piloto.': (
  'Direct bookings on your own site, housekeeping alerted at checkout and owner payouts. It is in a pilot phase: running in one pilot vacation-rental condominium, and the booking site and owner payouts are labeled as pilot.',
  'Reserva directa en tu sitio, limpieza avisada en el checkout y liquidación con el propietario. Está en piloto: funciona en un condominio piloto de alquiler vacacional, y el sitio de reservas y la liquidación con el propietario están marcados como piloto.'),
 'Site de reservas próprio, no endereço do condomínio ou da pousada, com acomodações, fotos, datas, valor e regras da casa.': (
  "Your own booking site, at the condominium's or inn's address, with rooms, photos, dates, prices and house rules.",
  'Sitio de reservas propio, en la dirección web del condominio o de la posada, con alojamientos, fotos, fechas, precio y reglas de la casa.'),
 'O hóspede faz o pedido em três passos; ele entra como pré-reserva e a equipe confirma no sistema.': (
  'Guests send a request in three steps; it comes in as a pre-booking and the team confirms it in the system.', 'El huésped hace la solicitud en tres pasos; entra como prerreserva y el equipo la confirma en el sistema.'),
 'A limpeza é disparada pelo horário de checkout, com checklist com foto para a camareira.': (
  'Cleaning is triggered by the checkout time, with a photo checklist for housekeeping.', 'La limpieza se activa con la hora de checkout, con lista de verificación con foto para la camarera.'),
 'Relatório de acerto por proprietário, em PDF, com o líquido a repassar.': ('A payout report per owner, in PDF, with the net amount due.', 'Informe de liquidación por propietario, en PDF, con el neto a pagarle.'),
 # ---- vendeaqui
 'CRM de vendas': ('Sales CRM', 'CRM de ventas'),
 'CRM em que o funil anda quando o time registra contato, proposta e venda. Grátis para 1 usuário.': (
  'A CRM where the pipeline moves when the team logs a contact, a proposal or a sale. Free for 1 user.', 'CRM en el que el embudo avanza cuando el equipo registra contacto, propuesta y venta. Gratis para 1 usuario.'),
 'Grátis para 1 usuário.': ('Free for 1 user.', 'Gratis para 1 usuario.'),
 'O funil anda sozinho': ('The pipeline moves by itself', 'El embudo avanza solo'),
 'CRM em que o funil anda quando o time registra contato, proposta e venda. A conta é aberta pela equipe, numa conversa.': (
  'A CRM where the pipeline moves when the team logs a contact, a proposal or a sale. Our team opens the account with you, in a conversation.',
  'CRM en el que el embudo avanza cuando el equipo registra contacto, propuesta y venta. Nuestro equipo abre la cuenta, en una conversación.'),
 'O lead avança quando a prova é registrada: contato, demonstração, proposta ou venda.': (
  'A lead moves forward when the proof is logged: contact, demo, proposal or sale.', 'El lead avanza cuando se registra la prueba: contacto, demostración, propuesta o venta.'),
 'O funil nunca regride, e "não atendeu" não marca o lead como perdido.': (
  'The pipeline never moves backward, and "no answer" does not mark a lead as lost.', 'El embudo nunca retrocede, y "no contestó" no marca el lead como perdido.'),
 'O botão do lead abre o WhatsApp com a mensagem pronta.': ('The lead button opens WhatsApp with the message ready.', 'El botón del lead abre WhatsApp con el mensaje listo.'),
 'Aviso de lead sem primeiro contato para o dono e depois para o gestor, contando só horário útil.': (
  'An alert for leads without a first contact, to the lead owner and then to the manager, counting business hours only.',
  'Aviso de lead sin primer contacto al responsable y después al gerente, contando solo el horario laboral.'),
 # ---- Corpflix
 'Mídia indoor': ('Digital signage', 'Publicidad en pantallas'),
 'TV de mídia indoor: a equipe instala o player, publica o que você manda e acompanha a tela.': (
  'Digital signage TV: our team installs the player, publishes what you send and keeps an eye on the screen.', 'TV con publicidad en tu local: el equipo instala el reproductor, publica lo que envías y vigila la pantalla.'),
 'Sob orçamento.': ('By quote.', 'Según cotización.'),
 'A tela que trabalha enquanto as pessoas esperam': ('The screen that works while people wait', 'La pantalla que trabaja mientras la gente espera'),
 'TV de mídia indoor: a equipe instala o player, publica o que você manda e acompanha a tela. Não é preciso comprar servidor: basta uma TV com Android ou um aparelho pequeno ligado a ela.': (
  'Digital signage TV: our team installs the player, publishes what you send and keeps an eye on the screen. No server to buy: an Android TV, or a small device plugged into your TV, is enough.',
  'TV con publicidad en tu local: el equipo instala el reproductor, publica lo que envías y vigila la pantalla. No hay que comprar servidor: basta un TV con Android o un aparato pequeño conectado a él.'),
 'Você manda a peça pelo WhatsApp (vídeo, imagem, áudio ou recado escrito), e quem publica é a equipe.': (
  'You send the piece on WhatsApp (video, image, audio or a written note), and our team publishes it.', 'Envías la pieza por WhatsApp (video, imagen, audio o mensaje escrito), y la publica el equipo.'),
 'Cada peça entra nos dias e horários definidos: a promoção do almoço só aparece no almoço.': (
  'Each piece runs on the days and times you set: the lunch special only shows at lunch.', 'Cada pieza sale en los días y horarios definidos: la promoción del almuerzo solo aparece al almuerzo.'),
 'Tela fora do ar por mais de uma hora vira alerta para a equipe.': ('A screen that is down for over an hour becomes an alert for our team.', 'Una pantalla fuera de línea por más de una hora genera una alerta para el equipo.'),
 'O conteúdo fica guardado na própria TV: se a internet cai, a tela continua tocando.': (
  'Content is stored on the TV itself: if the internet goes down, the screen keeps playing.', 'El contenido queda guardado en el propio TV: si se cae internet, la pantalla sigue funcionando.'),
 # ---- acompanhaobra
 'Gestão de obra': ('Construction management', 'Gestión de obra'),
 'A obra do contrato ao termo de conclusão: cotação, cronograma, medição e aditivo. A primeira é grátis.': (
  'Your project from contract to completion certificate: quotes, schedule, progress billing and change orders. The first one is free.',
  'La obra, del contrato al acta de terminación: cotización, cronograma, corte de obra y otrosí. La primera es gratis.'),
 'A primeira obra é grátis.': ('Your first project is free.', 'La primera obra es gratis.'),
 'A obra deixa de morar no WhatsApp': ('Your project moves out of WhatsApp', 'La obra deja de vivir en WhatsApp'),
 'A obra do contrato ao termo de conclusão: cotação, cronograma, medição e aditivo. Tudo dentro do sistema, sem planilha paralela.': (
  'Your project from contract to completion certificate: quotes, schedule, progress billing and change orders. All inside the system, no side spreadsheet.',
  'La obra, del contrato al acta de terminación: cotización, cronograma, corte de obra y otrosí. Todo dentro del sistema, sin hoja de cálculo paralela.'),
 'A cotação gera um link que o fornecedor responde sem criar login; as propostas ficam lado a lado.': (
  'Each quote request creates a link that suppliers answer without signing up; the proposals sit side by side.', 'La cotización genera un enlace que el proveedor responde sin crear cuenta; las propuestas quedan lado a lado.'),
 'O aditivo é assinado pelas partes e aplicado na parcela seguinte do empreiteiro.': (
  "Change orders are signed by both parties and applied to the contractor's next payment.", 'El otrosí lo firman las partes y se aplica en el siguiente pago del contratista.'),
 'O pagamento do empreiteiro é por medição, e a retenção de INSS entra na parcela automaticamente.': (
  'Contractors are paid by measured progress, and the INSS withholding (Brazilian social security) is applied to the payment automatically.',
  'El contratista cobra por avance medido, y la retención de INSS (seguridad social de Brasil) entra en el pago automáticamente.'),
 'O termo de conclusão exige a assinatura do contratante e do empreiteiro para a obra fechar.': (
  'The completion certificate needs the signatures of both client and contractor before the project closes.', 'El acta de terminación exige la firma del contratante y del contratista para cerrar la obra.'),
 # ---- atendeaqui
 'Atendimento': ('Customer support', 'Atención al cliente'),
 'WhatsApp, chat do site e Telegram numa caixa só, com vários atendentes. Grátis com 1 atendente.': (
  'WhatsApp, website chat and Telegram in one inbox, with several agents. Free with 1 agent.', 'WhatsApp, chat del sitio y Telegram en una sola bandeja, con varios agentes. Gratis con 1 agente.'),
 'Grátis com 1 atendente.': ('Free with 1 agent.', 'Gratis con 1 agente.'),
 'Ninguém fica sem resposta': ('No one is left without an answer', 'Nadie se queda sin respuesta'),
 'WhatsApp, chat do site e Telegram numa caixa só, com vários atendentes. Quando a conversa sai do roteiro, o robô passa para uma pessoa com o histórico inteiro.': (
  'WhatsApp, website chat and Telegram in one inbox, with several agents. When a conversation goes off script, the bot hands it to a person with the full history.',
  'WhatsApp, chat del sitio y Telegram en una sola bandeja, con varios agentes. Cuando la conversación se sale del guion, el robot la pasa a una persona con el historial completo.'),
 'Uma caixa de entrada única junta WhatsApp (quantos números quiser), chat do site e Telegram.': (
  'A single inbox brings together WhatsApp (as many numbers as you like), website chat and Telegram.', 'Una sola bandeja de entrada reúne WhatsApp (cuantos números quieras), chat del sitio y Telegram.'),
 'O robô passa para o humano com o histórico inteiro: o cliente não repete.': (
  'The bot hands over to a person with the full history: customers do not repeat themselves.', 'El robot le pasa a una persona el historial completo: el cliente no repite.'),
 'A fila se distribui sozinha: rodízio, menos carregado, ou puxar na mão.': (
  'The queue distributes itself: round robin, least busy, or picked by hand.', 'La fila se reparte sola: por turnos, al menos ocupado, o tomándola a mano.'),
 'Dois relógios de SLA marcam em vermelho quem está esperando demais.': ('Two SLA timers flag in red whoever has been waiting too long.', 'Dos relojes de SLA marcan en rojo a quien lleva demasiado tiempo esperando.'),
 # ---- baterponto
 'Ponto eletrônico': ('Time clock', 'Control de asistencia'),
 'Ponto no celular do funcionário, com o comprovante na tela no mesmo segundo. Grátis até 2 pessoas.': (
  "Clocking in on the employee's phone, with the receipt on screen in the same second. Free for up to 2 people.", 'Marcación de asistencia en el celular del empleado, con el comprobante en pantalla en el mismo segundo. Gratis hasta 2 personas.'),
 'Grátis até 2 pessoas.': ('Free for up to 2 people.', 'Gratis hasta 2 personas.'),
 'Ponto no celular, comprovante na tela na hora': ('Clock in on the phone, receipt on screen right away', 'Se marca en el celular, comprobante en pantalla al instante'),
 'Ponto no celular do funcionário, com o comprovante na tela no mesmo segundo. Ninguém apaga uma batida: correção é pedido do funcionário, aprovado pelo gestor.': (
  "Clocking in on the employee's phone, with the receipt on screen in the same second. No one deletes a punch: corrections are requested by the employee and approved by the manager.",
  'Marcación de asistencia en el celular del empleado, con el comprobante en pantalla en el mismo segundo. Nadie borra una marcación: la corrección la pide el empleado y la aprueba el gerente.'),
 'O registro sai com NSR (Número Sequencial de Registro) na tela do funcionário, no mesmo segundo.': (
  "Each punch gets its NSR (sequential record number) on the employee's screen, in the same second.", 'El registro sale con NSR (número secuencial de registro) en la pantalla del empleado, en el mismo segundo.'),
 'Correção existe como pedido do funcionário, aprovado pelo gestor, com histórico do antes e depois.': (
  'Corrections are requested by the employee and approved by the manager, with a before-and-after history.', 'La corrección es una solicitud del empleado, aprobada por el gerente, con historial del antes y el después.'),
 'Bate sem sinal, no subsolo ou na obra, com a hora real preservada, e sincroniza depois.': (
  'Works without signal, in the basement or on site, keeps the real time and syncs later.', 'Marca sin señal, en el sótano o en la obra, conserva la hora real y sincroniza después.'),
 'Modo kiosk: um tablet na entrada atende quem não tem celular.': ('Kiosk mode: a tablet at the entrance serves people without a phone.', 'Modo kiosco: una tablet en la entrada atiende a quien no tiene celular.'),
 # ---- Seevia
 'Vizinhança solidária': ('Neighborhood watch', 'Vecindario solidario'),
 'As câmeras da sua casa no celular, ao vivo e gravadas, com os vizinhos que aceitarem ver junto.': (
  'Your home cameras on your phone, live and recorded, with the neighbors who agree to watch together.', 'Las cámaras de tu casa en el celular, en vivo y grabadas, con los vecinos que acepten ver juntos.'),
 'As câmeras da sua casa no celular': ('Your home cameras on your phone', 'Las cámaras de tu casa en el celular'),
 'As câmeras da sua casa no celular, ao vivo e gravadas, com os vizinhos que aceitarem ver junto. A câmera é privada por padrão, e o compartilhamento com a vizinhança depende de aceite.': (
  'Your home cameras on your phone, live and recorded, with the neighbors who agree to watch together. Cameras are private by default, and sharing with the neighborhood requires consent.',
  'Las cámaras de tu casa en el celular, en vivo y grabadas, con los vecinos que acepten ver juntos. La cámara es privada por defecto, y compartirla con el vecindario depende de que se acepte.'),
 'Câmeras da casa no celular, ao vivo e gravadas.': ('Home cameras on your phone, live and recorded.', 'Cámaras de la casa en el celular, en vivo y grabadas.'),
 'Gravação por movimento na nuvem, com linha do tempo de 24h.': ('Motion-triggered cloud recording, with a 24-hour timeline.', 'Grabación por movimiento en la nube, con línea de tiempo de 24 horas.'),
 'Vizinhança compartilhada por opt-in: a câmera é privada por padrão.': ('Neighborhood sharing is opt-in: cameras are private by default.', 'Se comparte con el vecindario solo si aceptas: la cámara es privada por defecto.'),
 'Aplicativo para Android, no Google Play.': ('Android app, on Google Play.', 'Aplicación para Android, en Google Play.'),
 # ---- Seu Condomínio
 'Sistema de condomínio e administradora: financeiro, portaria, app do morador e assembleia online.': (
  "Software for condominiums and management companies: finances, front desk, resident app and online owners' meetings.", 'Sistema para condominio y administradora: finanzas, portería, app del residente y asamblea en línea.'),
 'O condomínio inteiro, num só lugar': ('The whole condominium in one place', 'Todo el condominio en un solo lugar'),
 'Sistema de condomínio e administradora: financeiro, portaria, app do morador e assembleia online. Feito para síndicos, administradoras de condomínio e conselhos.': (
  "Software for condominiums and management companies: finances, front desk, resident app and online owners' meetings. Made for board presidents, management companies and condo boards.",
  'Sistema para condominio y administradora: finanzas, portería, app del residente y asamblea en línea. Hecho para administradores, empresas administradoras y consejos.'),
 'Financeiro: cobranças, taxa de condomínio dividida entre as unidades e conferência do extrato do banco.': (
  'Finances: billing, HOA fees split among the units and bank statement reconciliation.', 'Finanzas: cobros, cuota de administración dividida entre las unidades y revisión del extracto del banco.'),
 'Portaria: cadastro de acesso por rosto, tag, cartão e placa, e portaria ao vivo com entradas, portões e alertas.': (
  'Front desk: access by face, tag, card and license plate, and a live view of entries, gates and alerts.', 'Portería: registro de acceso por rostro, tag, tarjeta y placa, y portería en vivo con ingresos, portones y alertas.'),
 'App do morador e chatbot no WhatsApp para os moradores.': ('Resident app and a WhatsApp chatbot for residents.', 'App del residente y chatbot de WhatsApp para los residentes.'),
 'Portaria do Futuro': ('The front desk of the future', 'La portería del futuro'),
 'Síndico': ('Board president', 'Administrador'), 'Previsão orçamentária': ('Budget', 'Presupuesto'),
 'Morador': ('Resident', 'Residente'), '2ª via de boleto': ('Boleto copy', 'Copia del boleto'),
 'Porteiro': ('Concierge', 'Portero'), 'Visitantes': ('Visitors', 'Visitantes'),
 'Contador': ('Accountant', 'Contador'), 'Inadimplência': ('Delinquency', 'Morosidad'),
 'Advogado': ('Lawyer', 'Abogado'), 'Acordos': ('Payment plans', 'Acuerdos de pago'),
 'Acesso biométrico': ('Biometric access', 'Acceso biométrico'), 'Biometria': ('Biometrics', 'Biometría'),
 # ---- FAQ
 'O corpfy investe em startups?': ('Does corpfy invest in startups?', '¿corpfy invierte en startups?'),
 'Não. O corpfy não investe dinheiro em empresas e não recebe projetos de fora. Ele cria os próprios produtos, todos sobre o mesmo motor. Se você tem um problema de negócio que nenhum sistema resolve, conte no WhatsApp: o próximo produto pode sair dele.': (
  'No. corpfy does not put money into companies and does not take outside projects. It builds its own products, all on the same engine. If you have a business problem that no system solves, tell us on WhatsApp: the next product may come from it.',
  'No. corpfy no invierte dinero en empresas ni recibe proyectos de afuera. Crea sus propios productos, todos sobre el mismo motor. Si tienes un problema de negocio que ningún sistema resuelve, cuéntanos por WhatsApp: el próximo producto puede salir de ahí.'),
 'Já sou cliente. Onde eu entro?': ('I am already a customer. Where do I sign in?', 'Ya soy cliente. ¿Dónde entro?'),
 'Cada produto tem a sua entrada, no endereço produto.corpfy.com/logar: condominio, baterponto, atendeaqui, acompanhaobra, tv, vendeaqui, hospedagem e fada. O Sistema da Escola entra por app.sistemadaescola.com.br, e o Seevia é um app para Android. No portfólio, cada cartão tem o botão Entrar.': (
  'Each product has its own sign-in page, at product.corpfy.com/logar, where product is condominio, baterponto, atendeaqui, acompanhaobra, tv, vendeaqui, hospedagem or fada. Sistema da Escola signs in at app.sistemadaescola.com.br, and Seevia is an Android app. On this page, each card has its Sign in button.',
  'Cada producto tiene su propia entrada, en producto.corpfy.com/logar, donde producto es condominio, baterponto, atendeaqui, acompanhaobra, tv, vendeaqui, hospedagem o fada. Al Sistema da Escola se entra por app.sistemadaescola.com.br, y Seevia es una app para Android. En esta página, cada tarjeta tiene el botón Entrar.'),
 'Quanto custa?': ('How much does it cost?', '¿Cuánto cuesta?'),
 'Cada produto tem o seu preço. Vários começam grátis: o baterponto até 2 pessoas, o atendeaqui com 1 atendente, o vendeaqui para 1 usuário, a primeira obra no acompanhaobra e as 2 primeiras unidades no reservarhospedagem. O Corpflix é sob orçamento, a Fada é orçada depois do diagnóstico, e o Sistema da Escola é orçado no WhatsApp.': (
  'Each product has its own price. Several start free: baterponto for up to 2 people, atendeaqui with 1 agent, vendeaqui for 1 user, your first project on acompanhaobra and the first 2 units on reservarhospedagem. Corpflix is priced by quote, Fada is quoted after an assessment, and Sistema da Escola is quoted on WhatsApp.',
  'Cada producto tiene su precio. Varios empiezan gratis: baterponto hasta 2 personas, atendeaqui con 1 agente, vendeaqui para 1 usuario, la primera obra en acompanhaobra y las 2 primeras unidades en reservarhospedagem. Corpflix es según cotización, Fada se cotiza después del diagnóstico, y el Sistema da Escola se cotiza por WhatsApp.'),
 'Os produtos são de empresas diferentes?': ('Are the products from different companies?', '¿Los productos son de empresas diferentes?'),
 'Não. Todos são da mesma empresa e rodam no mesmo motor. Cada um tem nome, site e preço próprios, e você contrata só o que usar.': (
  'No. They all come from the same company and run on the same engine. Each one has its own name, website and price, and you sign up only for the products you use.',
  'No. Todos son de la misma empresa y funcionan sobre el mismo motor. Cada uno tiene nombre, sitio y precio propios, y contratas solo lo que uses.'),
 'Uso mais de um produto. Tenho um login só?': ('I use more than one product. Do I get a single login?', 'Uso más de un producto. ¿Tengo un solo acceso?'),
 'Não. Cada produto tem a sua entrada, e não existe pacote com todos. Você entra em cada um pelo endereço dele.': (
  'No. Each product has its own sign-in page, and there is no all-in-one bundle. You sign in to each one at its own address.', 'No. Cada producto tiene su entrada, y no existe un paquete con todos. Entras a cada uno por su dirección.'),
 'O que é o motor?': ('What is the engine?', '¿Qué es el motor?'),
 'É o sistema próprio sobre o qual os {n_ext} produtos são construídos. A primeira linha dele foi escrita em 2012, e hoje ele roda sistemas usados todos os dias.': (
  'It is our own system, on which the {n_ext} products are built. Its first line was written in 2012, and today it runs systems used every day.',
  'Es el sistema propio sobre el que se construyen los {n_ext} productos. Su primera línea se escribió en 2012, y hoy mueve sistemas que se usan todos los días.'),
 'Não sei qual produto serve para mim. E agora?': ('I do not know which product is right for me. What now?', 'No sé qué producto me sirve. ¿Y ahora?'),
 # ---- JSON-LD
 'Casa de produtos de software: {n_ext} produtos, cada um para um problema, todos sobre o mesmo motor próprio.': (
  'A house of software products: {n_ext} products, one for each problem, all on the same engine built in-house.', 'Casa de productos de software: {n_ext} productos, uno para cada problema, todos sobre el mismo motor propio.'),
 'Portfólio do corpfy': ('corpfy portfolio', 'Portafolio de corpfy'),
}

ATUAL = 'pt'
FALTAM: set[str] = set()
USADAS: set[str] = set()


def T(pt: str, **kw) -> str:
    """A frase na língua da página que está sendo gerada. Sem tradução: anota e o build cai no fim."""
    s = pt
    if ATUAL != 'pt':
        if pt in TR:
            USADAS.add(pt)
            s = TR[pt][LINGUAS.index(ATUAL) - 1]
        else:
            FALTAM.add(pt)
    return s.format(**kw) if kw else s


def confere() -> None:
    if FALTAM:
        raise SystemExit('Falta traduzir em tools/home/idiomas.py:\n  - ' + '\n  - '.join(sorted(FALTAM)))
    for pt in sorted(set(TR) - USADAS):
        print('aviso: tradução sem uso (a frase em português mudou?):', pt[:90])
