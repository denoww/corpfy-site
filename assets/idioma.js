/* Abre o site no idioma do aparelho (pt na raiz, /en/, /es/). Síncrono no head,
   ANTES do CSS e DEPOIS dos <link hreflang>: redireciona antes de pintar.
   Ordem: ?lang=xx (grava e vai pra xx) > escolha gravada (não redireciona) >
   navigator.languages > en. Robô não redireciona (o Google renderiza em en-US).
   Molde: assets/idioma.js do baterponto-site. Vai pro caminho do hreflang (vale em localhost), mantendo ?utm e #. */
(function () {
  var S = ['pt', 'en', 'es'], K = 'cf_idioma', D = document;
  function b(l) { l = String(l || '').slice(0, 2).toLowerCase(); return S.indexOf(l) > -1 ? l : ''; }
  function grava(l) { try { if (l) localStorage.setItem(K, l); } catch (e) {} }
  // Escolha explícita: clique no seletor PT · EN · ES.
  try {
    D.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('[data-idioma]');
      if (a) grava(b(a.getAttribute('data-idioma')));
    }, true);
  } catch (e) {}
  try {
    var pag = b(D.documentElement.lang) || 'pt', q = /[?&]lang=([a-z]{2})/i.exec(location.search),
      quero = q && b(q[1]);
    grava(quero);
    if (/bot|crawl|spider|slurp|google|bing|yandex|baidu|duckduck|facebookexternalhit|embedly|preview|lighthouse/i.test(navigator.userAgent)) return;
    if (!quero) {
      try { if (b(localStorage.getItem(K))) return; } catch (e) {}
      var ls = navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language];
      for (var i = 0; i < ls.length && !quero; i++) quero = b(ls[i]);
      quero = quero || 'en';
    }
    if (quero === pag) return;
    var vai = function () {
      var al = D.querySelectorAll('link[rel="alternate"][hreflang]');
      for (var j = 0; j < al.length; j++) if (b(al[j].getAttribute('hreflang')) === quero) {
        location.replace(new URL(al[j].href, location.href).pathname + location.search + location.hash);
        return 1;
      }
    };
    // hreflang abaixo do script: tenta de novo com o head inteiro lido.
    vai() || D.addEventListener('DOMContentLoaded', vai);
  } catch (e) {}
})();
