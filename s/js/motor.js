/* corpfy — o "motor" do hero em WebGL puro (sem biblioteca, sem CDN).
 * O HTML já traz um SVG estático equivalente: ele fica na tela se não houver JS, se o WebGL
 * falhar ou se o contexto cair. A figura ganha `motor--gl` (o CSS troca o SVG pelo canvas)
 * logo antes do 1º quadro; se ele falhar, a classe sai e o SVG volta. Produtos e cores vêm da lista `.motor__lista`
 * do próprio HTML — uma fonte só.
 * Movimento reduzido: desenha UM quadro parado. Fora da tela ou aba escondida: para o laço.
 */
(function () {
  'use strict';
  var fig = document.querySelector('.motor');
  if (!fig) return;
  var palco = fig.querySelector('.motor__palco');
  var cv = fig.querySelector('.motor__canvas');
  var dica = fig.querySelector('.motor__dica');
  var itens = [].slice.call(fig.querySelectorAll('.motor__lista li'));
  if (!palco || !cv || !itens.length) return;

  var gl = null;
  try {
    gl = cv.getContext('webgl', { alpha: true, antialias: true, premultipliedAlpha: true }) ||
         cv.getContext('experimental-webgl');
  } catch (e) { gl = null; }
  if (!gl) return;

  /* ---------- shaders: tudo é um quadrilátero; o fragment shader faz o brilho ---------- */
  var VS = 'attribute vec2 p;attribute vec4 c;attribute vec3 q;uniform vec2 r;' +
    'varying vec4 vc;varying vec3 vq;' +
    'void main(){vc=c;vq=q;gl_Position=vec4(p.x/r.x*2.-1.,1.-p.y/r.y*2.,0.,1.);}';
  var FS = 'precision mediump float;varying vec4 vc;varying vec3 vq;' +
    'void main(){float d=length(vq.xy);float a;' +
    'if(vq.z<.5){a=exp(-d*d*4.)*(1.-smoothstep(.8,1.,d));}' +           // 0 halo
    'else if(vq.z<1.5){a=1.-smoothstep(.78,1.,d);}' +                    // 1 disco
    'else if(vq.z<2.5){float y=abs(vq.y);a=exp(-y*y*3.)*(1.-smoothstep(.6,1.,y));}' + // 2 linha
    'else{a=1.-smoothstep(0.,.07,abs(d-.9));}' +                         // 3 anel
    'a*=vc.a;gl_FragColor=vec4(vc.rgb*a,a);}';

  function sh(tipo, src) {
    var s = gl.createShader(tipo);
    gl.shaderSource(s, src); gl.compileShader(s);
    return gl.getShaderParameter(s, gl.COMPILE_STATUS) ? s : null;
  }
  var vs = sh(gl.VERTEX_SHADER, VS), fs = sh(gl.FRAGMENT_SHADER, FS);
  if (!vs || !fs) return;
  var prog = gl.createProgram();
  gl.attachShader(prog, vs); gl.attachShader(prog, fs); gl.linkProgram(prog);
  if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) return;
  gl.useProgram(prog);
  var uR = gl.getUniformLocation(prog, 'r');
  var aP = gl.getAttribLocation(prog, 'p'), aC = gl.getAttribLocation(prog, 'c'), aQ = gl.getAttribLocation(prog, 'q');
  var buf = gl.createBuffer();
  gl.bindBuffer(gl.ARRAY_BUFFER, buf);
  var F = 9, MAXQ = 1400, V = new Float32Array(MAXQ * 6 * F), n = 0;
  gl.bufferData(gl.ARRAY_BUFFER, V.byteLength, gl.DYNAMIC_DRAW);
  gl.enableVertexAttribArray(aP); gl.vertexAttribPointer(aP, 2, gl.FLOAT, false, F * 4, 0);
  gl.enableVertexAttribArray(aC); gl.vertexAttribPointer(aC, 4, gl.FLOAT, false, F * 4, 8);
  gl.enableVertexAttribArray(aQ); gl.vertexAttribPointer(aQ, 3, gl.FLOAT, false, F * 4, 24);
  gl.enable(gl.BLEND);

  function vtx(x, y, c, a, qx, qy, m) {
    var o = n * F;
    V[o] = x; V[o + 1] = y; V[o + 2] = c[0]; V[o + 3] = c[1]; V[o + 4] = c[2]; V[o + 5] = a;
    V[o + 6] = qx; V[o + 7] = qy; V[o + 8] = m; n++;
  }
  // disco/halo/anel centrado em (x,y) com raio s
  function disco(x, y, s, c, a, m) {
    if (a <= 0.003 || s <= 0 || n > (MAXQ - 1) * 6) return;
    var x0 = x - s, x1 = x + s, y0 = y - s, y1 = y + s;
    vtx(x0, y0, c, a, -1, -1, m); vtx(x1, y0, c, a, 1, -1, m); vtx(x0, y1, c, a, -1, 1, m);
    vtx(x1, y0, c, a, 1, -1, m); vtx(x1, y1, c, a, 1, 1, m); vtx(x0, y1, c, a, -1, 1, m);
  }
  // segmento com brilho lateral; cor e alfa diferentes em cada ponta (gradiente)
  function linha(x0, y0, x1, y1, w, c0, a0, c1, a1) {
    if (n > (MAXQ - 1) * 6) return;
    var dx = x1 - x0, dy = y1 - y0, l = Math.sqrt(dx * dx + dy * dy) || 1;
    var nx = -dy / l * w, ny = dx / l * w;
    vtx(x0 + nx, y0 + ny, c0, a0, 0, 1, 2); vtx(x0 - nx, y0 - ny, c0, a0, 0, -1, 2); vtx(x1 + nx, y1 + ny, c1, a1, 0, 1, 2);
    vtx(x0 - nx, y0 - ny, c0, a0, 0, -1, 2); vtx(x1 - nx, y1 - ny, c1, a1, 0, -1, 2); vtx(x1 + nx, y1 + ny, c1, a1, 0, 1, 2);
  }

  /* ---------- cena ---------- */
  function hex(h) { h = h.replace('#', ''); return [parseInt(h.slice(0, 2), 16) / 255, parseInt(h.slice(2, 4), 16) / 255, parseInt(h.slice(4, 6), 16) / 255]; }
  function mistura(a, b, k) { return [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k]; }
  var VERDE = hex('#1DB954'), BRANCO = [1, 1, 1], PRETO = [0.07, 0.07, 0.07];

  // 3 planos orbitais inclinados (um "átomo"), 3 produtos em cada
  var PLANOS = [
    { inc: 1.32, nodo: 0.0, raio: 1.42 },
    { inc: 1.05, nodo: 2.1, raio: 1.22 },
    { inc: 1.18, nodo: -2.05, raio: 1.6 }
  ];
  var prods = itens.map(function (li, i) {
    var k = i % 3;
    return {
      nome: li.textContent.replace(/\s+/g, ' ').trim(),
      cor: hex(li.getAttribute('data-cor') || '#888888'),
      novo: i === 0,
      plano: PLANOS[k],
      fase: Math.floor(i / 3) * (Math.PI * 2 / 3) + k * 0.9 + 0.4,
      vel: 0.16 + k * 0.035,
      sx: 0, sy: 0, sz: 0, f: 1
    };
  });
  // campo de partículas: casca esférica em volta de tudo
  var PART = [], semente = 7;
  function rnd() { semente = (semente * 16807) % 2147483647; return (semente - 1) / 2147483646; }
  for (var i = 0; i < 170; i++) {
    var u = rnd() * 2 - 1, th = rnd() * Math.PI * 2, rr = 1.9 + rnd() * 1.7, s = Math.sqrt(1 - u * u);
    PART.push([rr * s * Math.cos(th), rr * u, rr * s * Math.sin(th), 0.6 + rnd() * 1.1, rnd() * 6.28]);
  }

  var W = 1, H = 1, dpr = 1, S = 1, cx = 0, cy = 0, t = 0;
  var yaw = 0.0, alvoYaw = 0, pitch = 0.3, alvoPitch = 0.3, cy0 = 0, sy0 = 0;
  var cyaw = 1, syaw = 0, cpit = 1, spit = 0;
  var escuro = false, ativo = -1, toqueAte = 0;

  // gira (x,y,z) pela câmera e projeta; devolve [sx, sy, z, f]
  function proj(x, y, z, o) {
    var x1 = x * cyaw + z * syaw, z1 = -x * syaw + z * cyaw;
    var y2 = y * cpit - z1 * spit, z2 = y * spit + z1 * cpit;
    var f = 5.2 / (5.2 - z2);
    o[0] = cx + x1 * f * S; o[1] = cy - y2 * f * S; o[2] = z2; o[3] = f;
    return o;
  }
  // ponto da órbita no ângulo a do plano p (círculo no plano XZ, inclinado em X, girado em Y)
  function orb(p, a, o) {
    var x = Math.cos(a) * p.raio, z = Math.sin(a) * p.raio;
    var ci = Math.cos(p.inc), si = Math.sin(p.inc);
    var y = -z * si; z = z * ci;
    var cn = Math.cos(p.nodo), sn = Math.sin(p.nodo);
    o[0] = x * cn + z * sn; o[1] = y; o[2] = -x * sn + z * cn;
    return o;
  }

  var tmp = [0, 0, 0, 0], tmp2 = [0, 0, 0, 0], w3 = [0, 0, 0];

  function quadro() {
    n = 0;
    cyaw = Math.cos(yaw); syaw = Math.sin(yaw); cpit = Math.cos(pitch); spit = Math.sin(pitch);
    var pulso = 0.5 + 0.5 * Math.sin(t * 2.4);
    var tinta = escuro ? BRANCO : PRETO;
    var rc = 0.36 * S;

    // 1. partículas
    for (var i = 0; i < PART.length; i++) {
      var pp = PART[i];
      proj(pp[0], pp[1], pp[2], tmp);
      var tw = 0.55 + 0.45 * Math.sin(t * 1.3 + pp[4]);
      var prox = Math.max(0, Math.min(1, (tmp[2] + 3.4) / 6.8));
      disco(tmp[0], tmp[1], pp[3] * dpr * tmp[3], tinta, (escuro ? 0.42 : 0.26) * tw * (0.35 + 0.65 * prox), 1);
    }

    // 2. órbitas (tracejadas, a metade de trás mais apagada)
    for (var k = 0; k < PLANOS.length; k++) {
      var SEG = 96;
      for (var j = 0; j < SEG; j += 2) {
        orb(PLANOS[k], j / SEG * Math.PI * 2, w3); proj(w3[0], w3[1], w3[2], tmp);
        orb(PLANOS[k], (j + 1) / SEG * Math.PI * 2, w3); proj(w3[0], w3[1], w3[2], tmp2);
        var fr = tmp[2] > 0 ? 1 : 0.45;
        linha(tmp[0], tmp[1], tmp2[0], tmp2[1], 1.1 * dpr, tinta, (escuro ? 0.24 : 0.2) * fr, tinta, (escuro ? 0.24 : 0.2) * fr);
      }
    }

    // posições dos produtos
    for (i = 0; i < prods.length; i++) {
      var pr = prods[i];
      orb(pr.plano, pr.fase + t * pr.vel, w3); proj(w3[0], w3[1], w3[2], tmp);
      pr.sx = tmp[0]; pr.sy = tmp[1]; pr.sz = tmp[2]; pr.f = tmp[3];
    }
    var ordem = prods.slice().sort(function (a, b) { return a.sz - b.sz; });

    // 3. linhas de energia do núcleo a cada produto + pacotes que viajam para fora
    for (i = 0; i < prods.length; i++) {
      pr = prods[i];
      var dx = pr.sx - cx, dy = pr.sy - cy, l = Math.sqrt(dx * dx + dy * dy) || 1;
      var bx = cx + dx / l * rc * 0.8, by = cy + dy / l * rc * 0.8;
      var fundo = pr.sz < 0 ? 0.55 : 1, hl = i === ativo ? 1.8 : 1;
      linha(bx, by, pr.sx, pr.sy, 2.2 * dpr * hl, VERDE, 0.5 * fundo * hl, pr.cor, (escuro ? 0.75 : 0.6) * fundo * hl);
      for (var m = 0; m < 2; m++) {
        var s = (t * 0.32 + i * 0.137 + m * 0.5) % 1;
        var px = bx + (pr.sx - bx) * s, py = by + (pr.sy - by) * s;
        var cc = mistura(VERDE, pr.cor, s);
        disco(px, py, 7 * dpr * (0.6 + 0.4 * pr.f), cc, Math.sin(Math.PI * s) * (escuro ? 0.95 : 0.7) * fundo, 0);
        disco(px, py, 1.8 * dpr, escuro ? BRANCO : cc, Math.sin(Math.PI * s) * 0.9 * fundo, 1);
      }
    }

    function no(pr) {
      var idx = prods.indexOf(pr), hl = idx === ativo ? 1.45 : 1;
      var raio = (6.5 + 2.5 * pr.f) * dpr * pr.f * hl;
      var lum = escuro ? mistura(pr.cor, BRANCO, 0.22) : pr.cor;
      disco(pr.sx, pr.sy, raio * 4.2, pr.cor, (escuro ? 0.75 : 0.42) * (pr.sz < 0 ? 0.7 : 1), 0);
      if (!escuro) disco(pr.sx, pr.sy, raio + 2.5 * dpr, BRANCO, 0.95, 1);
      disco(pr.sx, pr.sy, raio, lum, 1, 1);
      disco(pr.sx - raio * 0.3, pr.sy - raio * 0.3, raio * 0.45, BRANCO, 0.35, 0);
      if (pr.novo) {
        var k2 = (t * 0.45) % 1;
        disco(pr.sx, pr.sy, raio * (1.4 + 1.8 * k2), VERDE, (1 - k2) * 0.9, 3);
      }
    }

    // 4. produtos atrás do núcleo
    for (i = 0; i < ordem.length; i++) if (ordem[i].sz < 0) no(ordem[i]);

    // 5. núcleo: aura, onda que se expande, corpo, brilho
    disco(cx, cy, rc * (2.9 + 0.25 * pulso), VERDE, (escuro ? 0.5 : 0.34) * (0.8 + 0.2 * pulso), 0);
    var onda = (t / 2.6) % 1;
    disco(cx, cy, rc * (1.05 + 1.5 * onda), VERDE, (1 - onda) * 0.75, 3);
    var onda2 = (t / 2.6 + 0.5) % 1;
    disco(cx, cy, rc * (1.05 + 1.5 * onda2), VERDE, (1 - onda2) * 0.45, 3);
    disco(cx, cy, rc * (1 + 0.035 * pulso), VERDE, 1, 1);
    disco(cx - rc * 0.28, cy - rc * 0.32, rc * 0.55, BRANCO, 0.22, 0);

    // 6. produtos na frente
    for (i = 0; i < ordem.length; i++) if (ordem[i].sz >= 0) no(ordem[i]);

    gl.viewport(0, 0, cv.width, cv.height);
    gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT);
    if (escuro) gl.blendFunc(gl.ONE, gl.ONE); else gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
    gl.uniform2f(uR, cv.width, cv.height);
    gl.bufferSubData(gl.ARRAY_BUFFER, 0, V.subarray(0, n * F));
    gl.drawArrays(gl.TRIANGLES, 0, n);
    posicionaDica();
  }

  /* ---------- nome do produto no hover / toque ---------- */
  function posicionaDica() {
    if (!dica) return;
    // celular (sem hover): sem toque, o produto mais à frente mostra o nome de leve
    var idx = ativo, leve = false;
    if (idx < 0 && window.innerWidth < 600) {
      for (var i = 0, z = -1e9; i < prods.length; i++) if (prods[i].sz > z && prods[i].sy / dpr > 40) { z = prods[i].sz; idx = i; }
      leve = idx >= 0;
    }
    if (idx < 0) { if (!dica.hidden) dica.hidden = true; return; }
    dica.classList.toggle('motor__dica--leve', leve);
    var pr = prods[idx];
    if (dica.textContent !== pr.nome) dica.textContent = pr.nome;
    dica.style.setProperty('--m', '#' + pr.cor.map(function (v) { var h = Math.round(v * 255).toString(16); return h.length < 2 ? '0' + h : h; }).join(''));
    dica.style.left = (pr.sx / dpr) + 'px';
    dica.style.top = (pr.sy / dpr) + 'px';
    dica.hidden = false;
  }
  function maisPerto(ev, lim) {
    var b = cv.getBoundingClientRect(), x = (ev.clientX - b.left) * dpr, y = (ev.clientY - b.top) * dpr;
    var melhor = -1, md = lim * dpr;
    for (var i = 0; i < prods.length; i++) {
      var d = Math.hypot(prods[i].sx - x, prods[i].sy - y);
      if (d < md) { md = d; melhor = i; }
    }
    return { i: melhor, x: (x / W / dpr) * 2 - 1, y: (y / H / dpr) * 2 - 1 };
  }
  cv.addEventListener('pointermove', function (ev) {
    if (ev.pointerType === 'touch') return;
    var r = maisPerto(ev, 30);
    ativo = r.i; cv.style.cursor = r.i >= 0 ? 'pointer' : '';
    alvoYaw = r.x * 0.35; alvoPitch = 0.3 + r.y * 0.12;
    if (!rodando) quadro();
  });
  cv.addEventListener('pointerleave', function () { if (Date.now() > toqueAte) ativo = -1; alvoYaw = 0; alvoPitch = 0.3; if (!rodando) quadro(); });
  cv.addEventListener('pointerdown', function (ev) {
    var r = maisPerto(ev, ev.pointerType === 'touch' ? 40 : 30);
    ativo = r.i; toqueAte = Date.now() + 2600;
    if (ev.pointerType === 'touch') setTimeout(function () { if (Date.now() >= toqueAte) { ativo = -1; if (!rodando) quadro(); } }, 2700);
    if (!rodando) quadro();
  });

  /* ---------- tamanho, tema, laço ---------- */
  function mede() {
    var b = palco.getBoundingClientRect();
    W = Math.max(1, b.width); H = Math.max(1, b.height);
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    var cw = Math.round(W * dpr), ch = Math.round(H * dpr);
    // atribuir width/height LIMPA o canvas mesmo com o mesmo valor: só mexe se mudou
    if (cv.width === cw && cv.height === ch) return false;
    cv.width = cw; cv.height = ch;
    cx = cv.width / 2; cy = cv.height / 2;
    S = Math.min(cv.width * 0.44, cv.height * 0.39) / 1.6;
    return true;
  }
  function tema() {
    var d = document.documentElement.getAttribute('data-tema');
    escuro = d ? d === 'escuro' : !!(window.matchMedia && matchMedia('(prefers-color-scheme: dark)').matches);
  }
  var mqReduz = window.matchMedia ? matchMedia('(prefers-reduced-motion: reduce)') : null;
  var reduz = !!(mqReduz && mqReduz.matches);
  var visivel = true, rodando = false, ultimo = 0, raf = 0;

  function passo(agora) {
    if (!rodando) return;
    var dt = ultimo ? Math.min(0.05, (agora - ultimo) / 1000) : 0;
    ultimo = agora;
    t += dt;
    var kk = Math.min(1, dt * 3);
    yaw += (alvoYaw + t * 0.06 - yaw) * kk;
    pitch += (alvoPitch - pitch) * kk;
    quadro();
    raf = requestAnimationFrame(passo);
  }
  function decide() {
    var deve = visivel && !document.hidden && !reduz;
    if (deve && !rodando) { rodando = true; ultimo = 0; raf = requestAnimationFrame(passo); }
    else if (!deve && rodando) { rodando = false; cancelAnimationFrame(raf); }
    if (!rodando) quadro();
  }

  tema(); mede();
  // começa no instante em que os 9 produtos estão mais espalhados (o quadro parado do
  // movimento reduzido é este, e nenhum produto fica escondido atrás de outro)
  var melhor = 0, melhorD = -1;
  for (var tt = 0; tt < 40; tt += 0.25) {
    t = tt; yaw = tt * 0.06; cyaw = Math.cos(yaw); syaw = Math.sin(yaw); cpit = Math.cos(pitch); spit = Math.sin(pitch);
    var pts = prods.map(function (pr) { orb(pr.plano, pr.fase + tt * pr.vel, w3); return proj(w3[0], w3[1], w3[2], [0, 0, 0, 0]); });
    var md = 1e9;
    for (var a = 0; a < pts.length; a++) {
      md = Math.min(md, Math.hypot(pts[a][0] - cx, pts[a][1] - cy) * 1.6);
      for (var b = a + 1; b < pts.length; b++) md = Math.min(md, Math.hypot(pts[a][0] - pts[b][0], pts[a][1] - pts[b][1]));
    }
    if (md > melhorD) { melhorD = md; melhor = tt; }
  }
  t = melhor; yaw = melhor * 0.06;
  // o canvas precisa estar VISÍVEL quando o quadro é desenhado: desenhado com display:none,
  // o buffer é descartado na composição e o canvas aparece vazio até o próximo quadro
  fig.classList.add('motor--gl');
  mede(); quadro();
  if (gl.getError() !== gl.NO_ERROR || gl.isContextLost()) { fig.classList.remove('motor--gl'); return; }
  fig.setAttribute('data-motor', 'gl');

  if (window.ResizeObserver) new ResizeObserver(function () { if (mede()) quadro(); }).observe(palco);
  else window.addEventListener('resize', function () { if (mede()) quadro(); });
  new MutationObserver(function () { tema(); if (!rodando) quadro(); })
    .observe(document.documentElement, { attributes: true, attributeFilter: ['data-tema'] });
  if (window.matchMedia) {
    var mqTema = matchMedia('(prefers-color-scheme: dark)');
    (mqTema.addEventListener ? mqTema.addEventListener.bind(mqTema, 'change') : mqTema.addListener.bind(mqTema))(function () { tema(); if (!rodando) quadro(); });
    if (mqReduz) (mqReduz.addEventListener ? mqReduz.addEventListener.bind(mqReduz, 'change') : mqReduz.addListener.bind(mqReduz))(function () { reduz = mqReduz.matches; decide(); });
  }
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (es) { visivel = es[es.length - 1].isIntersecting; decide(); }).observe(palco);
  }
  document.addEventListener('visibilitychange', decide);
  cv.addEventListener('webglcontextlost', function (e) {
    e.preventDefault(); rodando = false; cancelAnimationFrame(raf);
    fig.classList.remove('motor--gl'); fig.setAttribute('data-motor', 'svg');
  });
  decide();
})();
