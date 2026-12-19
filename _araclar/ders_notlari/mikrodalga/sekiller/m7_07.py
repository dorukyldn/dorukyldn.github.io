"""M7-07 şekilleri: dal hatlı dördün hibrit, çift/tek kip yarım devreleri ve frekans yanıtı."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/mikrodalga/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'
import matplotlib.pyplot as plt
import schemdraw, schemdraw.elements as elm
from matplotlib.ticker import FuncFormatter
def dec(v, p=None):
    s = f'{v:g}'; return s.replace('.', ',') if LANG == 'tr' else s
FMT = FuncFormatter(dec)

# ---- 1) Dal hatlı (branch-line) hibrit
d = schemdraw.Drawing(show=False); d.config(fontsize=10, unit=2)
d += elm.Dot(open=True).at((-1.5, 0)).label('1', 'left')
d += elm.Line().right(1.5)
d += (n1 := elm.Dot())
d += elm.Coax(length=4).right().label(r'$Z_0/\sqrt{2},\ \lambda/4$')
d += (n2 := elm.Dot())
d += elm.Line().right(1.5); d += elm.Dot(open=True).label('2', 'right')
d += elm.Coax(length=3.5).at(n1.center).down()
d += (n4 := elm.Dot())
d += elm.Coax(length=3.5).at(n2.center).down()
d += (n3 := elm.Dot())
d += elm.Coax(length=4).at(n4.center).right().label(r'$Z_0/\sqrt{2},\ \lambda/4$', loc='bottom')
d += elm.Line().at(n4.center).left(1.5); d += elm.Dot(open=True).label(T('4 (yalıtılmış)', '4 (isolated)'), 'left')
d += elm.Line().at(n3.center).right(1.5); d += elm.Dot(open=True).label('3', 'right')
d += elm.Label().at((n1.center[0] - 1.3, -0.9)).label(r'$Z_0,\ \lambda/4$')
d += elm.Label().at((n2.center[0] + 1.3, -0.9)).label(r'$Z_0,\ \lambda/4$')
d += elm.Line(ls=':', color=GR).at((-1.0, -1.75)).to((n2.center[0] + 1.0, -1.75))
d += elm.Label().at((n2.center[0] + 2.0, -1.75)).label(T('simetri', 'symmetry'), color=GR)
save_sd(d, str(OUT / f"m7-07-hibrit{SUF}.svg"))

# ---- 2) Çift ve tek kip yarım devreleri
d = schemdraw.Drawing(show=False); d.config(fontsize=10, unit=2)
def yarim(x0, tek):
    global d
    d += elm.Dot(open=True).at((x0, 0)).label('1', 'left')
    d += elm.Line().right(1.0)
    d += (a := elm.Dot())
    d += elm.Coax(length=3).right().label(r'$1/\sqrt{2},\ \lambda/4$')
    d += (b := elm.Dot())
    d += elm.Line().right(1.0); d += elm.Dot(open=True).label('2', 'right')
    for n in (a, b):
        d += elm.Coax(length=2).at(n.center).down().label(r'$1,\ \lambda/8$', loc='bottom' if n is a else 'top')
        if tek:
            d += elm.Ground()
        else:
            d += elm.Dot(open=True)
    d += elm.Label().at((x0 + 2.5, -3.2)).label(
        T('tek kip: kısa devre saplama, $Y=-j$', 'odd mode: shorted stub, $Y=-j$') if tek
        else T('çift kip: açık devre saplama, $Y=j$', 'even mode: open stub, $Y=j$'))
yarim(0, False)
yarim(8.5, True)
save_sd(d, str(OUT / f"m7-07-kip{SUF}.svg"))

# ---- 3) Frekans yanıtı
def line(Y, i, j, Z, th):
    a = -1j / Z / np.tan(th); b = 1j / Z / np.sin(th)
    Y[i, i] += a; Y[j, j] += a; Y[i, j] += b; Y[j, i] += b
def S_bl(fr):
    th = np.pi / 2 * fr; Y = np.zeros((4, 4), complex); zs = 1 / np.sqrt(2)
    line(Y, 0, 1, zs, th); line(Y, 3, 2, zs, th); line(Y, 0, 3, 1, th); line(Y, 1, 2, 1, th)
    I = np.eye(4); return (I - Y) @ np.linalg.inv(I + Y)
f = np.linspace(0.6, 1.4, 1601)
ss = np.array([S_bl(x) for x in f])
db = lambda x: 20 * np.log10(np.abs(x) + 1e-12)
fig, (ax, bx) = plt.subplots(2, 1, figsize=(6.4, 5.2), sharex=True, gridspec_kw=dict(height_ratios=[2.2, 1]))
ax.plot(f, db(ss[:, 0, 0]), color=COB, lw=1.8, label='$S_{11}$')
ax.plot(f, db(ss[:, 3, 0]), color=GR, lw=1.6, ls='--', label='$S_{41}$')
ax.plot(f, db(ss[:, 1, 0]), color=ACC, lw=1.8, label='$S_{21}$')
ax.plot(f, db(ss[:, 2, 0]), color='#111111', lw=1.4, ls=':', label='$S_{31}$')
ax.axhline(-20, color=GR, lw=0.7)
ax.axvspan(0.94755, 1.05245, color=COB, alpha=0.08)
ax.set_ylim(-45, 1); ax.set_ylabel('dB'); ax.grid(alpha=0.3)
ax.legend(fontsize=8, loc='lower left', ncol=2)
ax.text(1.22, -30, T('$|S_{11}|<-20$ dB\n%10,5 bant', '$|S_{11}|<-20$ dB\n10.5 % band'), ha='center', fontsize=9, color=COB)
ph = np.angle(ss[:, 1, 0] / ss[:, 2, 0], deg=True)
bx.plot(f, ph, color=COB, lw=1.6)
bx.axhline(90, color=GR, lw=0.7)
bx.set_ylabel(T('faz farkı (°)', 'phase diff. (°)')); bx.set_xlabel('$f/f_0$'); bx.grid(alpha=0.3)
bx.xaxis.set_major_formatter(FMT)
fig.tight_layout()
save_mpl(fig, str(OUT / f"m7-07-yanit{SUF}.svg"))
