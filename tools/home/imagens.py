"""Fotos da home: converte o original (tools/propostas/home-v2/...) em WebP com srcset.

Chamado pelo build.py. Publica em s/img/home/<nome>-<largura>.webp (caminho RELATIVO, como o resto
da home: funciona no github.io e no domínio). O original fica em tools/, que o Pages não publica.

- Larguras 480, 800 e 1200, nunca acima da largura do original (sem ampliar); se o original
  ficar entre duas, a última variante é a largura dele.
- WebP q75 (medido no parecer técnico de 26/12/2026: -54% na mesma largura, -71% até 800 px).
- Toda <img> sai com width e height (a proporção do arquivo), decoding="async" e, fora da
  primeira dobra, loading="lazy". fetchpriority="high" só na foto principal (prio=True).
- Arquivo que já existe e é mais novo que o original não é refeito; o que sobrar em
  s/img/home/ sem ser usado é apagado no fim do build (limpar()).
"""
import pathlib
from PIL import Image

LARGURAS = (480, 800, 1200)
QUALIDADE = 75

_SITE = pathlib.Path(__file__).resolve().parents[2]
DESTINO = _SITE / 's/img/home'
USADOS: set[str] = set()


def _variantes(orig: pathlib.Path, nome: str):
    DESTINO.mkdir(parents=True, exist_ok=True)
    with Image.open(orig) as im:
        w0, h0 = im.size
        larguras = [w for w in LARGURAS if w < min(w0, LARGURAS[-1])] + [min(w0, LARGURAS[-1])]
        out = []
        for w in larguras:
            h = round(h0 * w / w0)
            arq = DESTINO / f'{nome}-{w}.webp'
            USADOS.add(arq.name)
            if not arq.exists() or arq.stat().st_mtime < orig.stat().st_mtime:
                im.convert('RGB').resize((w, h), Image.LANCZOS).save(arq, 'WEBP', quality=QUALIDADE, method=6)
            out.append((w, h, arq))
    return out


def img(orig, nome, sizes, *, lazy=True, prio=False, alt='', cls='', estilo=''):
    """<img> com srcset WebP. `orig` é relativo à raiz do site."""
    vs = _variantes(_SITE / orig, nome)
    rel = lambda p: str(p.relative_to(_SITE))
    w, h, maior = vs[-1]
    srcset = ', '.join(f'{rel(a)} {vw}w' for vw, _, a in vs)
    attrs = [f'src="{rel(maior)}"', f'srcset="{srcset}"', f'sizes="{sizes}"',
             f'width="{w}"', f'height="{h}"', f'alt="{alt}"', 'decoding="async"']
    if lazy:
        attrs.append('loading="lazy"')
    if prio:
        attrs.append('fetchpriority="high"')
    if cls:
        attrs.append(f'class="{cls}"')
    if estilo:
        attrs.append(f'style="{estilo}"')
    return '<img ' + ' '.join(attrs) + '>'


def limpar():
    """Apaga de s/img/home/ o que este build não usou (foto trocada não fica publicada à toa)."""
    if DESTINO.exists():
        for arq in DESTINO.iterdir():
            if arq.name not in USADOS:
                arq.unlink()
