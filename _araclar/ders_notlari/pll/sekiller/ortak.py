"""PLL serisi şekilleri için ortak yardımcılar (dil, blok çizimi, kayıt)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
from matplotlib.ticker import FuncFormatter
IMG = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/pll/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
SUF = "-en" if LANG == "en" else ""
GR = '#888888'
BK = '#111111'


def T(tr, en): return en if LANG == "en" else tr


def dec(v, p=None):
    s = f'{v:g}'
    return s.replace('.', ',') if LANG == 'tr' else s


FMT = FuncFormatter(dec)


def out(fig, ad, tight=True):
    if tight:
        fig.tight_layout()
    save_mpl(fig, str(IMG / f'{ad}{SUF}.svg'))


def fmt(*axes):
    """Eksen sayılarını dile göre yazar, üst ve sağ çerçeveyi kaldırır."""
    for a in axes:
        for ax in (a.xaxis, a.yaxis):
            if ax.get_scale() == 'linear':
                ax.set_major_formatter(FMT)
        a.spines['top'].set_visible(False)
        a.spines['right'].set_visible(False)


def canvas(w, h, xs, ys):
    """Blok çizimi için eksensiz, eşit ölçekli tuval."""
    fig, a = plt.subplots(figsize=(w, h))
    a.axis('off'); a.set_xlim(0, xs); a.set_ylim(0, ys); a.set_aspect('equal')
    return fig, a


def box(a, x, y, w, h, t, c=BK, fs=11):
    """Merkezi (x, y) olan kutu."""
    a.add_patch(plt.Rectangle((x - w/2, y - h/2), w, h, fc='none', ec=c, lw=1.6))
    a.text(x, y, t, ha='center', va='center', fontsize=fs, color=c)


def arr(a, *p, c=BK, ok=True, lw=1.5):
    """Noktalardan geçen kırık çizgi; son parça oklu."""
    p = np.array(p, float)
    a.plot(p[:, 0], p[:, 1], color=c, lw=lw, solid_capstyle='butt')
    if ok:
        a.annotate('', xy=p[-1], xytext=p[-2], arrowprops=dict(arrowstyle='-|>', color=c, lw=lw, shrinkA=0, shrinkB=0))


def summ(a, x, y, r=2.4, t='+', c=BK):
    """Toplama ('+') ya da çarpma ('x') düğümü."""
    a.add_patch(plt.Circle((x, y), r, fc='none', ec=c, lw=1.6))
    k = r*(.7 if t == 'x' else .6)
    for dx, dy in (((k, k), (k, -k)) if t == 'x' else ((k, 0), (0, k))):
        a.plot([x - dx, x + dx], [y - dy, y + dy], color=c, lw=1.4)


def dot(a, x, y, c=BK): a.plot([x], [y], 'o', color=c, ms=5)


def txt(a, x, y, t, c=BK, fs=10.5, **k): a.text(x, y, t, color=c, fontsize=fs, **{'ha': 'center', 'va': 'center', **k})
