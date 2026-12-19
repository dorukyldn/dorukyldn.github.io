"""M7-06 şekilleri: Wilkinson bölücü devresi, çift/tek kip yarım devreleri ve frekans yanıtı."""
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

# ---- 1) Eşit bölmeli Wilkinson bölücü
d = schemdraw.Drawing(show=False); d.config(fontsize=10, unit=2)
d += elm.Dot(open=True).at((0, 0)).label('1', 'left')
d += elm.Line().right(1.5).label('$Z_0$')
d += (j := elm.Dot())
d += elm.Line().up(1.6)
d += elm.Coax(length=3.5).right().label(r'$\sqrt{2}Z_0,\ \lambda/4$')
d += (a := elm.Dot())
d += elm.Line().right(1.5).label('$Z_0$')
d += elm.Dot(open=True).label('2', 'right')
d += elm.Line().at(j.center).down(1.6)
d += elm.Coax(length=3.5).right().label(r'$\sqrt{2}Z_0,\ \lambda/4$', loc='bottom')
d += (b := elm.Dot())
d += elm.Line().right(1.5).label('$Z_0$', loc='bottom')
d += elm.Dot(open=True).label('3', 'right')
d += elm.ResistorIEC().at(a.center).to(b.center).label('$2Z_0$', loc='bottom')
save_sd(d, str(OUT / f"m7-06-devre{SUF}.svg"))

# ---- 2) Çift ve tek kip yarım devreleri (normalize)
d = schemdraw.Drawing(show=False); d.config(fontsize=10, unit=2)
def yarim(x0, tek):
    global d
    d += (n1 := elm.Dot().at((x0, 0)).label('$V_1$', 'top'))
    if tek:
        d += elm.Line().down(1.0); d += elm.Ground()
    else:
        d += elm.ResistorIEC().down(1.6).label('$2$', loc='bottom'); d += elm.Ground()
    d += elm.Coax(length=3).at(n1.center).right().label(r'$\sqrt{2},\ \lambda/4$')
    d += (n2 := elm.Dot().label('$V_2$', 'top'))
    d += elm.ResistorIEC().down(1.6).label('$r/2$', loc='bottom')
    if tek:
        d += elm.Ground()
    else:
        d += elm.Dot(open=True); d += elm.Label().label(T('açık', 'open'), 'bottom', ofst=0.3)
    d += elm.Line().at(n2.center).right(1.0)
    d += elm.ResistorIEC().right().label('$1$')
    d += elm.SourceV().down(1.6).reverse().label('$2V_0$', loc='bottom', ofst=0.15)
    d += elm.Ground()
    d += elm.Label().at((x0 + 3.5, -2.9)).label(T('tek kip', 'odd mode') if tek else T('çift kip', 'even mode'))
yarim(0, False)
yarim(11, True)
save_sd(d, str(OUT / f"m7-06-kip{SUF}.svg"))

# ---- 3) Frekans yanıtı
def S_wk(fr):
    th = np.pi / 2 * fr; Z = np.sqrt(2)
    Y = np.zeros((3, 3), complex)
    for k in (1, 2):
        a = -1j / Z / np.tan(th); b = 1j / Z / np.sin(th)
        Y[0, 0] += a; Y[k, k] += a; Y[0, k] += b; Y[k, 0] += b
    Y[1, 1] += .5; Y[2, 2] += .5; Y[1, 2] -= .5; Y[2, 1] -= .5
    I = np.eye(3)
    return (I - Y) @ np.linalg.inv(I + Y)
f = np.linspace(0.3, 1.7, 1401)
ss = np.array([S_wk(x) for x in f])
db = lambda x: 20 * np.log10(np.abs(x) + 1e-12)
fig, ax = plt.subplots(figsize=(6.4, 3.6))
ax.plot(f, db(ss[:, 0, 0]), color=COB, lw=1.8, label='$S_{11}$')
ax.plot(f, db(ss[:, 1, 1]), color=ACC, lw=1.8, label='$S_{22}=S_{33}$')
ax.plot(f, db(ss[:, 1, 2]), color=GR, lw=1.6, ls='--', label='$S_{23}$')
ax.plot(f, db(ss[:, 1, 0]), color='#111111', lw=1.4, ls=':', label='$S_{21}=S_{31}$')
ax.axhline(-20, color=GR, lw=0.7)
ax.axvspan(0.8165, 1.1835, color=COB, alpha=0.08)
ax.text(0.58, -36, T('$\\lvert S_{11}\\rvert<-20$ dB\n%36,7 bant', '$|S_{11}|<-20$ dB\n36.7 % band').replace('\\lvert ', '|').replace('\\rvert', '|'), ha='center', fontsize=9, color=COB)
ax.set_ylim(-60, 2); ax.set_xlim(0.3, 1.7)
ax.set_xlabel('$f/f_0$'); ax.set_ylabel('dB')
ax.xaxis.set_major_formatter(FMT)
ax.legend(fontsize=8, loc='lower left', ncol=2); ax.grid(alpha=0.3)
fig.tight_layout()
save_mpl(fig, str(OUT / f"m7-06-yanit{SUF}.svg"))
